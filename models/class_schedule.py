from odoo import fields, models, api


class ClassSchedule(models.Model):
    _name = 'wb.class.schedule'
    _description = 'Class Schedule'

    schedule_name = fields.Char(string='Name', required=True)
    professor_id = fields.Many2one('wb.professor', string='Teacher', required=True)
    student_ids = fields.Many2many('wb.student', string='Students', required=True)
    class_id = fields.Many2many('wb.school.classes', string='Classes', required=True)

