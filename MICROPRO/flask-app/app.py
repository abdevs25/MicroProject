from flask import Flask, render_template, jsonify, request, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from dotenv import load_dotenv
import os

from models import Member

# Load environment variables
load_dotenv()

# Flask app setup
app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DB_URI')  # Ensure .env contains DB_URI
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'fallback_secret_key')  # Default if missing
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# Test database connection
try:
    with app.app_context():
        with db.engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        print("✅ Connected to the MySQL database successfully.")
except Exception as e:
    print("❌ Failed to connect to the database.")
    print(str(e))
    exit(1)  # Stops execution if DB connection fails

# Routes
@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/login', methods=['POST'])
def login():
    data = request.form  # Use request.json for API requests
    email = data.get('email')
    password = data.get('password')

    # Check if user exists in the MEMBERS table
    user = Member.query.filter_by(Mem_email=email).first()
    
    if user and user.Mem_password == password:
        # Store user session
        session['user_id'] = user.Mem_ID
        session['username'] = user.Mem_Name
        return jsonify({'message': 'Login successful', 'redirect_url': url_for('dashboard')}), 200
    else:
        return jsonify({'error': 'Invalid email or password'}), 401

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/register')
def register():
    return render_template('register.html')



if __name__ == '__main__':
    app.run(debug=True)
