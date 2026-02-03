# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class CustomerRiskHistory(models.Model):
    _name = 'customer.risk.history'
    _description = 'Historial de Cambios de Nivel de Riesgo'
    _order = 'change_date desc'
    _rec_name = 'partner_id'

    partner_id = fields.Many2one(
        'res.partner',
        string='Cliente',
        required=True,
        ondelete='cascade',
        index=True,
    )

    old_value = fields.Integer(
        string='Valor Anterior',
        required=True,
    )

    new_value = fields.Integer(
        string='Valor Nuevo',
        required=True,
    )

    old_category = fields.Selection(
        selection=[
            ('high', 'Riesgo Alto'),
            ('medium', 'Riesgo Medio'),
            ('low', 'Riesgo Bajo'),
            ('not_set', 'No Configurado'),
        ],
        string='Categoría Anterior',
    )

    new_category = fields.Selection(
        selection=[
            ('high', 'Riesgo Alto'),
            ('medium', 'Riesgo Medio'),
            ('low', 'Riesgo Bajo'),
            ('not_set', 'No Configurado'),
        ],
        string='Categoría Nueva',
    )

    user_id = fields.Many2one(
        'res.users',
        string='Usuario',
        required=True,
        default=lambda self: self.env.user,
        ondelete='restrict',
    )

    change_date = fields.Datetime(
        string='Fecha de Cambio',
        required=True,
        default=fields.Datetime.now,
        index=True,
    )

    notes = fields.Text(
        string='Notas',
        help='Observaciones sobre el cambio de nivel de riesgo',
    )

    # Campos computados
    change_type = fields.Char(
        string='Tipo de Cambio',
        compute='_compute_change_type',
        store=True,
    )

    risk_impact = fields.Selection(
        selection=[
            ('improved', 'Mejoró'),
            ('worsened', 'Empeoró'),
            ('neutral', 'Sin Cambio'),
        ],
        string='Impacto',
        compute='_compute_change_type',
        store=True,
    )

    old_color = fields.Char(
        string='Color Anterior',
        compute='_compute_colors',
    )

    new_color = fields.Char(
        string='Color Nuevo',
        compute='_compute_colors',
    )

    @api.depends('old_value', 'new_value')
    def _compute_change_type(self):
        """Calcula el tipo de cambio y su impacto"""
        for record in self:
            diff = record.new_value - record.old_value
            
            if diff > 0:
                record.change_type = 'Incremento de %d puntos' % diff
                record.risk_impact = 'improved'
            elif diff < 0:
                record.change_type = 'Reducción de %d puntos' % abs(diff)
                record.risk_impact = 'worsened'
            else:
                record.change_type = 'Sin cambio'
                record.risk_impact = 'neutral'

    @api.depends('old_category', 'new_category')
    def _compute_colors(self):
        """Calcula los colores según categorías"""
        color_map = {
            'high': '#dc3545',
            'medium': '#ffc107',
            'low': '#28a745',
            'not_set': '#6c757d',
        }
        
        for record in self:
            record.old_color = color_map.get(record.old_category, '#6c757d')
            record.new_color = color_map.get(record.new_category, '#6c757d')

    def name_get(self):
        """Personaliza el nombre mostrado en el registro"""
        result = []
        for record in self:
            name = '%s - %s → %s (%s)' % (
                record.partner_id.name,
                record.old_value,
                record.new_value,
                record.change_date.strftime('%d/%m/%Y %H:%M') if record.change_date else ''
            )
            result.append((record.id, name))
        return result