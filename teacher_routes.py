from flask import Blueprint, request
from models import Enrollment, Attendance, Grade
from extensions import db

teacher_bp=Blueprint('teacher',__name__)

@teacher_bp.route('/')
def home():
    return "Teacher Dashboard"

@teacher_bp.route('/attendance',methods=['POST'])
def attendance():
    a=Attendance(student_id=request.form['student_id'],course_id=request.form['course_id'],status=request.form['status'])
    db.session.add(a); db.session.commit()
    return "Attendance Marked"

@teacher_bp.route('/grade',methods=['POST'])
def grade():
    g=Grade(student_id=request.form['student_id'],course_id=request.form['course_id'],score=request.form['score'])
    db.session.add(g); db.session.commit()
    return "Grade Added"
