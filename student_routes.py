from flask import Blueprint, request
from models import Enrollment, Attendance, Grade
from extensions import db

student_bp=Blueprint('student',__name__)

@student_bp.route('/')
def home():
    return "Student Dashboard"

@student_bp.route('/enroll',methods=['POST'])
def enroll():
    e=Enrollment(student_id=request.form['student_id'],course_id=request.form['course_id'])
    db.session.add(e); db.session.commit()
    return "Enrolled"
