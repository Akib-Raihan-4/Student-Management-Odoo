from odoo import models, fields

class Course(models.Model):
    _name = 'student.management.course'
    _description = 'Course'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code', required=True)
    credit = fields.Integer(string = 'Course Credit', required = True)
    student_ids = fields.Many2many('student.management.student', string='Enrolled Students')

