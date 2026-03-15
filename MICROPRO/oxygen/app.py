#AUTHENTICATION AND DATABASE CONNECTIONS

from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# MySQL database connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://username:password123@localhost/GYM'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your_secret_key'  # Change this to a strong key

db = SQLAlchemy(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'


# User Model
class User(UserMixin, db.Model):
    __tablename__ = 'MEMBERS'  # Match the table name from GYM.sql
    Mem_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Mem_Name = db.Column(db.String(255), nullable=False)
    Mem_email = db.Column(db.String(255), unique=True, nullable=False)
    Mem_password = db.Column(db.String(255), nullable=False)
    Mem_Phone = db.Column(db.String(15), nullable=False)
    Mem_Gender = db.Column(db.String(1), nullable=False)
    Batch_ID = db.Column(db.Integer, nullable=False)
    Mem_Height = db.Column(db.Integer, nullable=False)
    Mem_Weight = db.Column(db.Integer, nullable=False)
    Mem_BMI = db.Column(db.Numeric(4, 2))
    Mem_Goal = db.Column(db.String(255), nullable=False)

    def get_id(self):
        return str(self.Mem_ID)  # Flask-Login requires this method

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Create database tables before first use
with app.app_context():
    db.create_all()


#REGISTRATION ROUTE

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('full_name')
        email = request.form.get('email')
        username = request.form.get('user_id')  # This will be stored as Mem_email
        password = request.form.get('password')
        phone = request.form.get('phone')
        gender = request.form.get('gender')
        batch_id = request.form.get('batch_id')
        height = request.form.get('height')
        weight = request.form.get('weight')
        bmi = round(int(weight) / ((int(height) / 100) ** 2), 2)  # BMI Calculation
        goal = request.form.get('goal')

        existing_user = User.query.filter_by(Mem_email=email).first()
        if existing_user:
            flash('Email already exists. Try another.', 'danger')
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        new_member = User(
            Mem_Name=name,
            Mem_email=email,
            Mem_password=hashed_password,
            Mem_Phone=phone,
            Mem_Gender=gender,
            Batch_ID=batch_id,
            Mem_Height=height,
            Mem_Weight=weight,
            Mem_BMI=bmi,
            Mem_Goal=goal
        )
        db.session.add(new_member)
        db.session.commit()

        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')


#LOGIN ROUTE

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('user_id_auth')  # This matches Mem_email
        password = request.form.get('pass_key')

        user = User.query.filter_by(Mem_email=email).first()
        if user and check_password_hash(user.Mem_password, password):
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password.', 'danger')

    return render_template('login.html')



#DASHBOARD ROUTE
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', name=current_user.Mem_Name, email=current_user.Mem_email, goal=current_user.Mem_Goal)


#LOGOUT ROUTE

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))


