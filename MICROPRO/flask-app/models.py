from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

# MEMBERS Table (User Model)
class Member(UserMixin, db.Model):
    __tablename__ = 'MEMBERS'
    
    Mem_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Mem_Name = db.Column(db.String(255), nullable=False)
    Mem_DOB = db.Column(db.Date, nullable=False)
    Mem_email = db.Column(db.String(255), unique=True, nullable=False)
    Mem_password = db.Column(db.String(255), nullable=False)
    Mem_Phone = db.Column(db.String(15), nullable=False)
    Mem_Gender = db.Column(db.String(1), nullable=False)
    Batch_ID = db.Column(db.Integer, db.ForeignKey('BATCHES.Batch_ID'), nullable=False)
    Mem_Height = db.Column(db.Integer, nullable=False)
    Mem_Weight = db.Column(db.Integer, nullable=False)
    Mem_BMI = db.Column(db.Numeric(4,2))
    Mem_Goal = db.Column(db.String(255), nullable=False)

    # Hash password before storing
    def set_password(self, password):
        self.Mem_password = generate_password_hash(password)

    # Check hashed password during login
    def check_password(self, password):
        return check_password_hash(self.Mem_password, password)

    # Required for Flask-Login
    def get_id(self):
        return str(self.Mem_ID)
# MEMBERSHIP Table
class Membership(db.Model):
    __tablename__ = 'MEMBERSHIP'
    
    Membership_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Mem_ID = db.Column(db.Integer, db.ForeignKey('MEMBERS.Mem_ID'), nullable=False)
    Gym_ID = db.Column(db.Integer, db.ForeignKey('GYM.Gym_ID'), nullable=False)
    Start_Date = db.Column(db.Date, nullable=False)
    End_Date = db.Column(db.Date, nullable=False)
    Fees = db.Column(db.Integer)

    member = db.relationship('Member', backref='memberships')
    gym = db.relationship('Gym', backref='memberships')

# GYM Table
class Gym(db.Model):
    __tablename__ = 'GYM'
    
    Gym_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Contact = db.Column(db.String(15), nullable=False)
    Location = db.Column(db.String(255), nullable=False)

# BATCHES Table
class Batch(db.Model):
    __tablename__ = 'BATCHES'
    
    Batch_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Batch_Time = db.Column(db.String(255), nullable=False)
    Gym_ID = db.Column(db.Integer, db.ForeignKey('GYM.Gym_ID'), nullable=False)
    T_ID = db.Column(db.Integer, db.ForeignKey('TRAINER.T_ID'), nullable=False)

    gym = db.relationship('Gym', backref='batches')
    trainer = db.relationship('Trainer', backref='batches')

# TRAINER Table
class Trainer(db.Model):
    __tablename__ = 'TRAINER'
    
    T_ID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    T_Name = db.Column(db.String(255), nullable=False)
    T_Gender = db.Column(db.String(1), nullable=False)
    T_Phone = db.Column(db.String(15), nullable=False)
    T_Add = db.Column(db.String(255), nullable=False)
    Gym_ID = db.Column(db.Integer, db.ForeignKey('GYM.Gym_ID'), nullable=False)

    gym = db.relationship('Gym', backref='trainers')
