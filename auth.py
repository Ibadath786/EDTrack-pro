from flask import Blueprint, render_template, redirect, request, session
from models import User
from extensions import db
from flask_login import login_user, logout_user

auth_bp=Blueprint('auth',__name__)

@auth_bp.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        email=request.form['email']
        password=request.form['password']
        user=User.query.filter_by(email=email,password=password).first()
        if user:
            login_user(user)
            return redirect('/')
    return "<h2>Login Page</h2><form method='post'><input name='email'><input name='password'><button>Login</button></form>"

@auth_bp.route('/logout')
def logout():
    logout_user()
    return redirect('/login')
