from odoo import fields, models, api
from datetime import date

class schoolClasses(models.Model):
    _name = 'wb.school.classes'
    _description = 'School Classes'

    name = fields.Char('Class Name', required=True)
    professor_ids = fields.Many2one('wb.professor', string='Professor')
    student_ids = fields.One2many('wb.school.class.student', 'class_id', string='Student')

class SchoolClassStudant(models.Model):
    _name = 'wb.school.class.student'
    _description = 'School Classes'

    student_id = fields.Many2one('wb.student', string='Student')
    class_id = fields.Many2one('wb.school.classes', string='Class')