from odoo import fields, models, api
from datetime import date

class SchoolYear(models.Model):

    _name = 'wb.school.year'
    _description = 'School Year'

    name = fields.Char(compute='_compute_name', store=True)
    start_date = fields.Date()
    end_date = fields.Date()
    student_ids = fields.Many2many('wb.student', string='Students')


    @api.depends('start_date', 'end_date')
    def _compute_name(self):
        for record in self:
            record.name = f"{record.start_date} - {record.end_date}"

