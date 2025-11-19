# -*- coding: utf-8 -*-

from odoo import fields, models, api
from datetime import date


class Student(models.Model):
    _name = 'wb.student'
    _description = 'Student Profile'

    name = fields.Char('Name', required=True)
    age = fields.Integer('Age', required=True)
    record_date = fields.Date('Record Date', default=lambda self: date.today())
    status = fields.Selection([('approved', 'Approved'), ('reproved', 'Reproved'), ('pending', 'Pending')], compute="_compute_status", string='Status', store=True)
    info_status = fields.One2many('wb.student.grade', 'student_id')
    schedule_class = fields.Many2one('wb.class.schedule', 'schedule_name')
    class_ids = fields.Many2one('wb.school.classes', string='Schedule', store=True)
    image = fields.Binary()


    @api.depends('info_status')
    def _compute_status(self):
        for record in self:
            if any(x.status == 'reproved' for x in record.info_status):
                record.status = 'pending'
            elif all(x.status == 'approved' for x in record.info_status):
                record.status = 'approved'
            else:
                record.status = 'reproved'

class escholarClass(models.Model):
    _name = 'wb.escholar_class'
    _description = 'Class'

    professor_ids = fields.Many2one('wb.professor', string='Professor')
    name = fields.Char('Name', required=True)






