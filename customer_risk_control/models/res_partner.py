# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ResPartner(models.Model):
    _inherit = 'res.partner'

    # Campo principal de nivel de riesgo
    risk_level = fields.Integer(
        string='Nivel de Riesgo',
        help='Nivel de riesgo del cliente (0-100). '
             '0-50: Alto (Rojo), 51-85: Medio (Amarillo), 86-100: Bajo (Verde)',
        default=0,
        tracking=True,
    )

    # Campos computados para clasificación
    risk_category = fields.Selection(
        selection=[
            ('high', 'Riesgo Alto'),
            ('medium', 'Riesgo Medio'),
            ('low', 'Riesgo Bajo'),
            ('not_set', 'No Configurado'),
        ],
        string='Categoría de Riesgo',
        compute='_compute_risk_category',
        store=True,
        help='Clasificación automática basada en el nivel de riesgo'
    )

    risk_color = fields.Char(
        string='Color de Riesgo',
        compute='_compute_risk_category',
        store=True,
        help='Color visual del nivel de riesgo'
    )

    risk_description = fields.Char(
        string='Descripción del Riesgo',
        compute='_compute_risk_category',
        store=True,
    )

    # Relación con historial
    risk_history_ids = fields.One2many(
        'customer.risk.history',
        'partner_id',
        string='Historial de Riesgo',
        help='Registro histórico de cambios en el nivel de riesgo'
    )

    risk_history_count = fields.Integer(
        string='Cambios de Riesgo',
        compute='_compute_risk_history_count'
    )

    # Campo para notas sobre el riesgo
    risk_notes = fields.Text(
        string='Notas sobre el Riesgo',
        help='Información adicional sobre el nivel de riesgo del cliente',
        tracking=True,
    )

    @api.depends('risk_level')
    def _compute_risk_category(self):
        """Calcula la categoría de riesgo basada en el nivel"""
        for partner in self:
            if partner.risk_level == 0 and not partner.risk_level:
                partner.risk_category = 'not_set'
                partner.risk_color = '#6c757d'  # Gris
                partner.risk_description = 'No configurado'
            elif 0 <= partner.risk_level <= 50:
                partner.risk_category = 'high'
                partner.risk_color = '#dc3545'  # Rojo intenso
                partner.risk_description = 'Cliente con alto riesgo comercial'
            elif 51 <= partner.risk_level <= 85:
                partner.risk_category = 'medium'
                partner.risk_color = '#ffc107'  # Amarillo
                partner.risk_description = 'Cliente con riesgo moderado'
            elif 86 <= partner.risk_level <= 100:
                partner.risk_category = 'low'
                partner.risk_color = '#28a745'  # Verde
                partner.risk_description = 'Cliente confiable'
            else:
                partner.risk_category = 'not_set'
                partner.risk_color = '#6c757d'
                partner.risk_description = 'Valor fuera de rango'

    @api.depends('risk_history_ids')
    def _compute_risk_history_count(self):
        """Cuenta los registros de historial"""
        for partner in self:
            partner.risk_history_count = len(partner.risk_history_ids)

    @api.constrains('risk_level')
    def _check_risk_level(self):
        """Valida que el nivel de riesgo esté en el rango correcto"""
        for partner in self:
            if partner.risk_level and (partner.risk_level < 0 or partner.risk_level > 100):
                raise ValidationError(
                    _('El nivel de riesgo debe estar entre 0 y 100.\n'
                      'Valor ingresado: %s') % partner.risk_level
                )

    def write(self, vals):
        """Sobrescribe write para registrar cambios en el historial"""
        for partner in self:
            if 'risk_level' in vals and vals['risk_level'] != partner.risk_level:
                # Crear registro en historial antes de actualizar
                old_value = partner.risk_level
                new_value = vals['risk_level']
                
                # Obtener categorías para mejor descripción
                old_category = partner.risk_category
                new_category = self._get_category_from_level(new_value)
                
                self.env['customer.risk.history'].create({
                    'partner_id': partner.id,
                    'old_value': old_value,
                    'new_value': new_value,
                    'old_category': old_category,
                    'new_category': new_category,
                    'user_id': self.env.user.id,
                    'change_date': fields.Datetime.now(),
                    'notes': vals.get('risk_notes', ''),
                })
                
                # Enviar notificación si es riesgo alto
                if new_value <= 50:
                    partner._send_high_risk_notification(old_value, new_value)
        
        return super(ResPartner, self).write(vals)

    def _get_category_from_level(self, level):
        """Método auxiliar para obtener categoría desde nivel"""
        if level == 0:
            return 'not_set'
        elif 0 < level <= 50:
            return 'high'
        elif 51 <= level <= 85:
            return 'medium'
        elif 86 <= level <= 100:
            return 'low'
        return 'not_set'

    def _send_high_risk_notification(self, old_value, new_value):
        """Envía notificación cuando el cliente pasa a riesgo alto"""
        self.ensure_one()
        
        # Obtener usuarios del grupo de ventas
        sales_group = self.env.ref('sales_team.group_sale_salesman', raise_if_not_found=False)
        if not sales_group:
            return
        
        # Crear mensaje en el chatter
        message = _(
            "<strong>⚠️ ALERTA DE RIESGO ALTO</strong><br/>"
            "El nivel de riesgo de este cliente ha cambiado:<br/>"
            "• Nivel anterior: <strong>%s</strong><br/>"
            "• Nivel actual: <strong>%s</strong> (Riesgo Alto)<br/>"
            "<br/>"
            "⚠️ <strong>No se podrán confirmar órdenes de venta</strong> "
            "hasta que el nivel de riesgo mejore por encima de 50."
        ) % (old_value, new_value)
        
        self.message_post(
            body=message,
            subject=_('Alerta: Cliente en Riesgo Alto'),
            message_type='notification',
            subtype_xmlid='mail.mt_note',
        )

    def action_view_risk_history(self):
        """Acción para ver el historial de riesgo"""
        self.ensure_one()
        return {
            'name': _('Historial de Riesgo - %s') % self.name,
            'type': 'ir.actions.act_window',
            'res_model': 'customer.risk.history',
            'view_mode': 'tree,form',
            'domain': [('partner_id', '=', self.id)],
            'context': {'default_partner_id': self.id},
        }

    def action_update_risk_level(self):
        """Acción para actualizar el nivel de riesgo con wizard"""
        self.ensure_one()
        return {
            'name': _('Actualizar Nivel de Riesgo'),
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
            'context': {'form_view_ref': 'customer_risk_control.view_partner_risk_update_form'},
        }