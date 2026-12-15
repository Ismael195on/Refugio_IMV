# -*- coding: utf-8 -*-

from odoo import models, fields, api


class solicitud(models.Model):
    _name = 'refugio.solicitud'
    _description = 'Clase solicitud'

    referencia = fields.Char(string='Referencia', required=True)
    fecha_solicitud = fields.Date(string='Fecha de solicitud', required=True)
    estado = fields.Selection([('pendiente', 'Pendiente'), ('aprobada', 'Aprobada'), ('rechazada', 'Rechazada')], string='Estado', default='pendiente', required=True)
    observaciones = fields.Text(string='Observaciones')

    # Relaciones a otras tablas
    adoptante_id = fields.Many2one('refugio.adoptante', string='Adoptante', required=True)
    animal_id = fields.Many2one('refugio.animal', string='Animal', required=True)
