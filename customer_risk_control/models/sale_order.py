# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    # Campos relacionados con riesgo del cliente
    partner_risk_level = fields.Integer(
        string='Nivel de Riesgo del Cliente',
        related='partner_id.risk_level',
        store=True,
        readonly=True,
    )

    partner_risk_category = fields.Selection(
        string='Categoría de Riesgo',
        related='partner_id.risk_category',
        store=True,
        readonly=True,
    )

    partner_risk_color = fields.Char(
        string='Color de Riesgo',
        related='partner_id.risk_color',
        readonly=True,
    )

    risk_warning_message = fields.Html(
        string='Mensaje de Riesgo',
        compute='_compute_risk_warning_message',
        sanitize=False,
    )

    can_confirm_order = fields.Boolean(
        string='Puede Confirmar',
        compute='_compute_can_confirm_order',
        help='Indica si la orden puede ser confirmada según el nivel de riesgo'
    )

    @api.depends('partner_id', 'partner_risk_level', 'partner_risk_category')
    def _compute_risk_warning_message(self):
        """Genera el mensaje de advertencia según el nivel de riesgo"""
        for order in self:
            if not order.partner_id:
                order.risk_warning_message = False
                continue

            risk_level = order.partner_risk_level
            risk_category = order.partner_risk_category

            # Cliente sin nivel de riesgo configurado
            if risk_category == 'not_set' or risk_level == 0:
                order.risk_warning_message = """
                    <div class="alert alert-danger" role="alert" style="margin: 10px 0;">
                        <h5 class="alert-heading">
                            <i class="fa fa-exclamation-triangle"></i> 
                            ⚠️ NIVEL DE RIESGO NO CONFIGURADO
                        </h5>
                        <p><strong>Antes de confirmar la orden de venta, es obligatorio 
                        diligenciar el nivel de riesgo del cliente.</strong></p>
                        <hr>
                        <p class="mb-0">
                            Por favor, acceda a la ficha del cliente y configure el 
                            nivel de riesgo antes de continuar.
                        </p>
                    </div>
                """
            
            # Riesgo Alto (0-50)
            elif risk_category == 'high':
                order.risk_warning_message = """
                    <div class="alert alert-danger" role="alert" style="margin: 10px 0;">
                        <h5 class="alert-heading">
                            <i class="fa fa-ban"></i> 
                            🔴 RIESGO ALTO - ORDEN BLOQUEADA
                        </h5>
                        <p><strong>El cliente presenta un nivel de riesgo alto 
                        (Nivel: %s/100).</strong></p>
                        <p><strong>No es posible confirmar la orden de venta 
                        bajo estas condiciones.</strong></p>
                        <hr>
                        <p class="mb-0">
                            <strong>Acciones requeridas:</strong><br/>
                            • Revisar historial crediticio del cliente<br/>
                            • Solicitar aprobación de gerencia comercial<br/>
                            • Actualizar nivel de riesgo si las condiciones mejoran
                        </p>
                    </div>
                """ % risk_level
            
            # Riesgo Medio (51-85)
            elif risk_category == 'medium':
                order.risk_warning_message = """
                    <div class="alert alert-warning" role="alert" style="margin: 10px 0;">
                        <h5 class="alert-heading">
                            <i class="fa fa-exclamation-circle"></i> 
                            🟡 RIESGO MEDIO - VALIDACIÓN RECOMENDADA
                        </h5>
                        <p><strong>El cliente presenta un nivel de riesgo medio 
                        (Nivel: %s/100).</strong></p>
                        <p>Se recomienda validar las condiciones comerciales 
                        antes de confirmar la operación.</p>
                        <hr>
                        <p class="mb-0">
                            <strong>Recomendaciones:</strong><br/>
                            • Verificar cartera pendiente<br/>
                            • Validar cupo de crédito disponible<br/>
                            • Considerar pago anticipado o garantías adicionales
                        </p>
                    </div>
                """ % risk_level
            
            # Riesgo Bajo (86-100)
            elif risk_category == 'low':
                order.risk_warning_message = """
                    <div class="alert alert-success" role="alert" style="margin: 10px 0;">
                        <h5 class="alert-heading">
                            <i class="fa fa-check-circle"></i> 
                            🟢 RIESGO BAJO - OPERACIÓN NORMAL
                        </h5>
                        <p><strong>El cliente cuenta con un nivel de riesgo bajo 
                        (Nivel: %s/100).</strong></p>
                        <p>La operación puede continuar con normalidad.</p>
                        <hr>
                        <p class="mb-0" style="color: #155724;">
                            ✓ Cliente confiable con buen historial comercial
                        </p>
                    </div>
                """ % risk_level
            
            else:
                order.risk_warning_message = False

    @api.depends('partner_id', 'partner_risk_category')
    def _compute_can_confirm_order(self):
        """Determina si la orden puede ser confirmada"""
        for order in self:
            risk_category = order.partner_risk_category
            
            # No se puede confirmar si:
            # 1. No hay cliente
            # 2. Riesgo no configurado
            # 3. Riesgo alto
            if not order.partner_id or risk_category in ['not_set', 'high']:
                order.can_confirm_order = False
            else:
                order.can_confirm_order = True

    def action_confirm(self):
        """Valida el nivel de riesgo antes de confirmar la orden"""
        for order in self:
            if not order.partner_id:
                continue
            
            risk_level = order.partner_risk_level
            risk_category = order.partner_risk_category
            
            # Validación 1: Riesgo no configurado
            if risk_category == 'not_set' or risk_level == 0:
                raise UserError(
                    _('❌ NO SE PUEDE CONFIRMAR LA ORDEN\n\n'
                      'Antes de confirmar la orden de venta, es obligatorio '
                      'diligenciar el nivel de riesgo del cliente.\n\n'
                      'Cliente: %s\n\n'
                      'Por favor, acceda a la ficha del cliente y configure '
                      'el nivel de riesgo.') % order.partner_id.name
                )
            
            # Validación 2: Riesgo alto
            if risk_category == 'high':
                raise UserError(
                    _('🔴 ORDEN BLOQUEADA - RIESGO ALTO\n\n'
                      'El cliente presenta un nivel de riesgo alto.\n'
                      'No es posible confirmar la orden de venta bajo estas condiciones.\n\n'
                      'Cliente: %s\n'
                      'Nivel de Riesgo: %s/100 (Riesgo Alto)\n\n'
                      'ACCIONES REQUERIDAS:\n'
                      '• Revisar historial crediticio del cliente\n'
                      '• Solicitar aprobación de gerencia comercial\n'
                      '• Actualizar nivel de riesgo si las condiciones mejoran') % 
                      (order.partner_id.name, risk_level)
                )
            
            # Validación 3: Riesgo medio - Registrar advertencia en el chatter
            if risk_category == 'medium':
                order.message_post(
                    body=_(
                        '<strong>⚠️ ADVERTENCIA - RIESGO MEDIO</strong><br/>'
                        'Esta orden fue confirmada con un cliente de riesgo medio.<br/>'
                        'Nivel de Riesgo: <strong>%s/100</strong><br/>'
                        'Confirmado por: <strong>%s</strong><br/>'
                        '<br/>'
                        'Se recomienda seguimiento especial a esta operación.'
                    ) % (risk_level, self.env.user.name),
                    subject=_('Orden Confirmada - Cliente Riesgo Medio'),
                    message_type='notification',
                    subtype_xmlid='mail.mt_note',
                )
            
            # Validación 4: Riesgo bajo - Registro opcional
            if risk_category == 'low':
                order.message_post(
                    body=_(
                        '✓ Orden confirmada - Cliente con nivel de riesgo bajo (%s/100)'
                    ) % risk_level,
                    message_type='notification',
                    subtype_xmlid='mail.mt_note',
                )
        
        return super(SaleOrder, self).action_confirm()

    @api.onchange('partner_id')
    def _onchange_partner_id_risk_warning(self):
        """Muestra advertencia al seleccionar un cliente de alto riesgo"""
        if self.partner_id and self.partner_id.risk_category == 'high':
            return {
                'warning': {
                    'title': _('⚠️ Cliente de Alto Riesgo'),
                    'message': _(
                        'ATENCIÓN: El cliente seleccionado tiene un nivel de riesgo alto.\n\n'
                        'Cliente: %s\n'
                        'Nivel de Riesgo: %s/100\n\n'
                        'No será posible confirmar esta orden de venta hasta que '
                        'el nivel de riesgo mejore.'
                    ) % (self.partner_id.name, self.partner_id.risk_level)
                }
            }
        elif self.partner_id and self.partner_id.risk_category == 'not_set':
            return {
                'warning': {
                    'title': _('⚠️ Riesgo No Configurado'),
                    'message': _(
                        'El cliente seleccionado no tiene configurado su nivel de riesgo.\n\n'
                        'Cliente: %s\n\n'
                        'Debe configurar el nivel de riesgo antes de confirmar la orden.'
                    ) % self.partner_id.name
                }
            }

    def action_view_partner_risk(self):
        """Acción para ver la ficha del cliente con enfoque en riesgo"""
        self.ensure_one()
        return {
            'name': _('Información de Riesgo - %s') % self.partner_id.name,
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'view_mode': 'form',
            'res_id': self.partner_id.id,
            'target': 'new',
            'context': {
                'default_risk_level': self.partner_risk_level,
            }
        }