from odoo import models, fields, api

class Student(models.Model):
    _name = 'student.management.student'
    _description = 'Student'

    name = fields.Char(string='Name', required=True)
    email = fields.Char(string='Email')
    roll_no = fields.Char(string='Roll No', required=True)
    department = fields.Char(string='Department')
    course_ids = fields.Many2many('student.management.course', string='Enrolled Courses')

    def action_show_enrolled_courses(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Enrolled Courses',
            'res_model': 'student.management.course',
            'view_mode': 'list,form',
            'domain': [('id', 'in', self.course_ids.ids)],
            'target': 'current',
        }
