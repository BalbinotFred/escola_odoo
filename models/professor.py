# -*- coding: utf-8 -*-

from odoo import fields, models
from datetime import date


class Professor(models.Model):
    _name = 'wb.professor'
    _inherit = ['avatar.mixin','mail.thread','mail.activity.mixin' ]
    _description = 'Professor Profile'

    user_id = fields.Many2one('res.users', string='Name', required=True)
    name = fields.Char(related='user_id.name', string='Name', required=True)
    age = fields.Integer('Age')
    record_date = fields.Date('Record Date', default=lambda self: date.today())
    professor_ids = fields.Many2one('wb.professor', string='Professor')
    class_ids =fields.Many2many('wb.school.classes', string='Classes')
