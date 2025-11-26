from flask import Blueprint, request
from models import User, Course
from extensions import db

admin_bp=Blueprint('admin',__name__)

@admin_bp.route('/')
def dashboard():
    return "Admin Dashboard"

@admin_bp.route('/create_teacher',methods=['POST'])
def create_teacher():
    u=User(email=request.form['email'],password='teacher123',role='teacher')
    db.session.add(u); db.session.commit()
    return "Teacher Created"

@admin_bp.route('/create_course',methods=['POST'])
def create_course():
    c=Course(name=request.form['name'], teacher_id=request.form['teacher_id'])
    db.session.add(c); db.session.commit()
    return "Course Created"
