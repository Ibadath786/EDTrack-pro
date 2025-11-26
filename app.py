from flask import Flask, redirect
from config import Config
from extensions import db, login_manager
from models import User
from auth import auth_bp
from admin_routes import admin_bp
from teacher_routes import teacher_bp
from student_routes import student_bp
import os

def create_app():
    app=Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(uid):
        return User.query.get(int(uid))

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(teacher_bp, url_prefix='/teacher')
    app.register_blueprint(student_bp, url_prefix='/student')

    with app.app_context():
        db.create_all()

    @app.route('/')
    def home():
        return redirect('/login')

    @app.route('/init-admin')
    def init_admin():
        if not User.query.filter_by(email='admin@example.com').first():
            u=User(email='admin@example.com',password='admin123',role='admin')
            db.session.add(u); db.session.commit()
        return "Admin created: admin@example.com / admin123"

    return app

if __name__=='__main__':
    app=create_app()
    port=int(os.environ.get("PORT",8000))
    app.run(host="0.0.0.0",port=port)
