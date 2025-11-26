from extensions import db
from flask_login import UserMixin

class User(db.Model, UserMixin):
    id=db.Column(db.Integer, primary_key=True)
    email=db.Column(db.String(120), unique=True, nullable=False)
    password=db.Column(db.String(120), nullable=False)
    role=db.Column(db.String(20), nullable=False)  # admin, teacher, student

class Course(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(120))
    teacher_id=db.Column(db.Integer, db.ForeignKey('user.id'))

class Enrollment(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    student_id=db.Column(db.Integer, db.ForeignKey('user.id'))
    course_id=db.Column(db.Integer, db.ForeignKey('course.id'))

class Attendance(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    student_id=db.Column(db.Integer)
    course_id=db.Column(db.Integer)
    status=db.Column(db.String(10)) # present/absent

class Grade(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    student_id=db.Column(db.Integer)
    course_id=db.Column(db.Integer)
    score=db.Column(db.Float)
