# -*- coding: utf-8 -*-

from odoo import models, fields, api


class adoptante(models.Model):
    _name = 'refugio.adoptante'
    _description = 'Clase adoptante'

    nombre = fields.Char(string='Nombre', required=True)
    apellidos = fields.Char(string='Apellidos', required=True)
    dni = fields.Char(string='DNI', required=True)
    telefono = fields.Char(string='Teléfono', required=True)
    email = fields.Char(string='Email')
    fecha_alta = fields.Date(string='Fecha de alta', required=True)

    # Relacion a otra tabla
    solicitud_ids = fields.One2many('refugio.solicitud', 'adoptante_id', string='Solicitudes')

    #Campos calculados
    nombre_completo = fields.Char(string='Nombre completo', compute='compute_nombre_completo')
    total_solicitudes = fields.Integer(string='Total de solicitudes', compute='compute_total_solicitudes')

    @api.depends('nombre', 'apellidos')
    def compute_nombre_completo(self):
        for adoptante in self:
            if adoptante.nombre and adoptante.apellidos:
                adoptante.nombre_completo = f"{adoptante.nombre} {adoptante.apellidos}"
            else:
                adoptante.nombre_completo = ""

    @api.depends('solicitud_ids')
    def compute_total_solicitudes(self):
        for adoptante in self:
            adoptante.total_solicitudes = len(adoptante.solicitud_ids)


