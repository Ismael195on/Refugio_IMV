# -*- coding: utf-8 -*-

from odoo import models, fields, api


class animal(models.Model):
    _name = 'refugio.animal'
    _description = 'Clase animal'

    nombre = fields.Char(string='Nombre', required=True)
    especie = fields.Selection([('perro', 'Perro'), ('gato', 'Gato'), ('otro', 'Otro')], string='Especie', required=True)
    raza = fields.Char(string='Raza')
    sexo = fields.Selection([('macho', 'Macho'), ('hembra', 'Hembra')], string='Sexo', required=True)
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento')
    fecha_ingreso = fields.Date(string='Fecha de ingreso', required=True)

    # Espero a preguntar, pq en clase lo dimos como Binary y no como Image

    #imagen = fields.I

    estado = fields.Selection([('disponible', 'Disponible'), ('en_proceso', 'En proceso de adopción'), ('adoptado', 'Adoptado')], required=True)

    # Aunque no tenga creado aun el modelo de solicitud
    # en la rúbrica como pone que el nombre tecnico debe de ser "refugio.solicitud" pues ya estaria preparado
    
    solicitud_ids = fields.One2many("refugio.solicitud", "animal_id", string="Solicitudes de adopción")
    total_solicitudes = fields.Integer(string="Total de solicitudes", compute="compute_total_solicitudes")

    @api.depends('solicitud_ids')
    def compute_total_solicitudes(self):
        for solicitudes in self:
            solicitudes.total_solicitudes = len(solicitudes.solicitud_ids)

