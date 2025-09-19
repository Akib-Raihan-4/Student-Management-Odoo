# Student Management Module (Odoo 18)

## Overview
The **Student Management** module allows you to manage students and courses in Odoo 18.  
It includes:

- Student and Course models.
- Many-to-many relationship between students and courses (enrollment).
- Form and List (Tree) views for both students and courses.
- Menu integration under **Student Management**.

This module is built to demonstrate Odoo basics, relational models, and clean UI implementation.

---

## Features

1. **Students**
   - Add, edit, and view student details.
   - Fields: Name, Email, Roll Number, Department.
   - Enroll in one or multiple courses using a many-to-many relation.

2. **Courses**
   - Add, edit, and view courses.
   - Fields: Name, Code, Credit.
   - View students enrolled in each course.

3. **Views**
   - List (Tree) view: shows all students or courses in a table.
   - Form view: edit or add new records, including enrollment.

4. **Menus**
   - Access via **Student Management → Students / Courses**.

---

## Installation Steps

1. Copy the `student_management` folder to your Odoo `addons` directory
2. Restart the Odoo server
3. Update the Apps list in Odoo
4. Go to Apps → Search for “Student Management” → Install.

