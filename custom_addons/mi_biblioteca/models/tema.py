from odoo import fields, models


class Tema(models.Model):
    _name = 'biblioteca.tema'
    _description = 'Tema'

    name = fields.Char(string='Nombre', required=True)