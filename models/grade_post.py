from odoo import fields, models, api
from datetime import date


class GradePost(models.Model):
    _name = 'wb.grade.post'
    _description = 'Grade Post'

    name = fields.Char('Name', required=True)
    school_year_id = fields.Many2one('wb.school.year', string='School Year')
    grade_ids = fields.One2many('wb.student.grade', 'grade_post_id', string='Grades')

    @api.depends('start_date', 'end_date')
    def _compute_name(self):
        for record in self:
            record.name = f"{record.start_date} - {record.end_date}"

class StudentGrade(models.Model):
    _name ='wb.student.grade'
    _description = 'Student Grade'

    grade_post_id = fields.Many2one('wb.grade.post', string='Grade')
    escholar_class_id = fields.Many2one('wb.escholar_class', string='Class')
    student_id = fields.Many2one('wb.student', string='Student')
    professor_id = fields.Many2one(related='escholar_class_id.professor_ids', string='Professor')
    grade_1 = fields.Float('Grade 1')
    grade_2= fields.Float('Grade 2')
    grade_3 = fields.Float('Grade 3')
    grade_4 = fields.Float('Grade 4')
    avg_grade = fields.Float('Average Grade', compute='_compute_avg_grade', store=True)
    status = fields.Selection([('approved', 'Approved'), ('reproved', 'Reproved')], string='Status', compute='_compute_status', store=True)

    @api.onchange('grade_1')
    def onchange_grade_1(self):
        for record in self:
            if record.grade_1 < 0 or record.grade_1 > 10:
                record.grade_1 = 0

    @api.onchange('grade_2')
    def onchange_grade_2(self):
        for record in self:
            if record.grade_2 < 0 or record.grade_2 > 10:
                record.grade_2 = 0

    @api.onchange('grade_3')
    def onchange_grade_3(self):
        for record in self:
            if record.grade_3 < 0 or record.grade_3 > 10:
                record.grade_3 = 0

    @api.onchange('grade_4')
    def onchange_grade_4(self):
        for record in self:
            if record.grade_4 < 0 or record.grade_4 > 10:
                record.grade_4 = 0


    @api.depends('grade_1', 'grade_2', 'grade_3', 'grade_4')
    def _compute_avg_grade(self):
        for record in self:
            record.avg_grade = (record.grade_1 + record.grade_2 + record.grade_3 + record.grade_4) / 4

    @api.depends('grade_1', 'grade_2', 'grade_3', 'grade_4')
    def _compute_status(self):
        for record in self:
            if record.avg_grade >= 7:
                record.status = 'approved'
            else:
                record.status = 'reproved'

