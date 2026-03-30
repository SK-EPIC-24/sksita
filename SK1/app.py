"""
S.I.T.A – School of Indian Traditional Arts
Premium Odissi Dance Academy Website
Flask Application with Database

Author: Your Name
Date: 2024
"""

from flask import Flask, render_template, request, jsonify
import os
import sqlite3
from datetime import datetime

# Initialize Flask application
app = Flask(
    __name__,
    template_folder='templates',
    static_folder='.',
    static_url_path=''
)

# ========== CONFIGURATION ==========
app.config['JSON_SORT_KEYS'] = False
DATABASE = 'sita_submissions.db'

# ========== DATABASE INITIALIZATION ==========
def init_db():
    """Initialize the database with submissions table."""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# ========== HELPER FUNCTIONS ==========
def save_submission(name, email, phone, subject, message):
    """Save a contact form submission to the database."""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        INSERT INTO submissions (name, email, phone, subject, message)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, email, phone, subject, message))
    conn.commit()
    submission_id = c.lastrowid
    conn.close()
    return submission_id

def get_all_submissions():
    """Retrieve all submissions from the database."""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('SELECT * FROM submissions ORDER BY submitted_at DESC')
    submissions = c.fetchall()
    conn.close()
    return submissions

# ========== ROUTES ==========

@app.route('/')
@app.route('/index')
@app.route('/index.html')
@app.route('/index.html')
def home():
    return app.send_static_file('index.html')

@app.route('/explore')
@app.route('/templates/explore.html')
def explore():
    return render_template('explore.html')

@app.route('/gallery')
@app.route('/gallery.html')
@app.route('/templates/gallery.html')
def gallery():
    return render_template('gallery.html')

@app.route('/testimonials')
@app.route('/testimonials.html')
@app.route('/templates/testimonials.html')
def testimonials():
    return render_template('testimonials.html')

@app.route('/contact')
@app.route('/contact.html')
@app.route('/templates/contact.html')
def contact():
    return render_template('contact.html')

@app.route('/login')
@app.route('/login.html')
@app.route('/templates/login.html')
def login():
    return render_template('login.html')

@app.route('/submissions')
@app.route('/submissions.html')
@app.route('/templates/submissions.html')
def submissions():
    return render_template('submissions.html')

@app.route('/admin-dashboard')
@app.route('/admin-dashboard.html')
@app.route('/templates/admin-dashboard.html')
def admin_dashboard():
    return render_template('admin-dashboard.html')

# ========== API ENDPOINTS ==========

@app.route('/api/contact', methods=['POST'])
def submit_contact():
    """API endpoint to handle contact form submissions. Data is SAVED to SQLite database."""
    try:
        data = request.get_json()
        required_fields = ['name', 'email', 'subject', 'message']
        
        if not all(field in data for field in required_fields):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        email = data.get('email', '').strip()
        if '@' not in email:
            return jsonify({'success': False, 'message': 'Invalid email address'}), 400
        
        name = data.get('name', '').strip()
        phone = data.get('phone', '').strip()
        subject = data.get('subject', '').strip()
        message = data.get('message', '').strip()
        
        submission_id = save_submission(name, email, phone, subject, message)
        
        print(f"\n✅ NEW SUBMISSION SAVED (ID: {submission_id})")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")
        print(f"Subject: {subject}")
        print(f"Message: {message}")
        print(f"----------------------------\n")
        
        return jsonify({'success': True, 'message': 'Thank you for your message! We will get back to you soon.', 'submission_id': submission_id}), 200
    
    except Exception as e:
        print(f"Error processing contact form: {str(e)}")
        return jsonify({'success': False, 'message': 'An error occurred. Please try again later.'}), 500

@app.route('/api/submissions', methods=['GET'])
def view_submissions():
    """API endpoint to view all submissions from database."""
    try:
        submissions = get_all_submissions()
        submission_list = []
        for sub in submissions:
            submission_list.append({'id': sub[0], 'name': sub[1], 'email': sub[2], 'phone': sub[3], 'subject': sub[4], 'message': sub[5], 'submitted_at': sub[6]})
        
        return jsonify({'success': True, 'count': len(submission_list), 'submissions': submission_list}), 200
    
    except Exception as e:
        print(f"Error retrieving submissions: {str(e)}")
        return jsonify({'success': False, 'message': 'Error retrieving submissions'}), 500

@app.route('/api/newsletter', methods=['POST'])
def subscribe_newsletter():
    """API endpoint for newsletter subscription."""
    try:
        data = request.get_json()
        email = data.get('email', '').strip()
        
        if not email or '@' not in email:
            return jsonify({'success': False, 'message': 'Please provide a valid email address'}), 400
        
        print(f"Newsletter subscription: {email}")
        return jsonify({'success': True, 'message': 'Thank you for subscribing! Check your email for confirmation.'}), 200
    
    except Exception as e:
        print(f"Error processing newsletter subscription: {str(e)}")
        return jsonify({'success': False, 'message': 'An error occurred. Please try again later.'}), 500

@app.route('/api/classes', methods=['GET'])
def get_classes():
    """API endpoint to retrieve available classes."""
    classes_data = [
        {'id': 1, 'level': 'Beginner', 'description': 'Perfect for those new to Odissi. Learn basic movements and rhythm.', 'schedule': 'Monday–Friday: 5:00 PM – 6:30 PM, Saturday: 10:00 AM – 11:30 AM', 'duration': '3–6 months', 'pricing': '$150/month'},
        {'id': 2, 'level': 'Intermediate', 'description': 'For students with basic knowledge. Refine techniques and learn compositions.', 'schedule': 'Monday–Friday: 6:30 PM – 8:00 PM, Saturday: 12:00 PM – 1:30 PM', 'duration': '6–12 months', 'pricing': '$200/month'},
        {'id': 3, 'level': 'Advanced', 'description': 'Intensive training for dedicated practitioners aiming to master the full repertoire.', 'schedule': 'By appointment', 'duration': '12+ months (ongoing)', 'pricing': '$250/month'}
    ]
    return jsonify({'success': True, 'classes': classes_data}), 200

@app.route('/api/testimonials', methods=['GET'])
def get_testimonials():
    """API endpoint to retrieve student testimonials."""
    testimonials_data = [
        {'id': 1, 'name': 'Priya Sharma', 'years': 2, 'level': 'Intermediate', 'feedback': 'Learning Odissi at S.I.T.A has been transformative. The personalized guidance is exceptional.', 'rating': 5},
        {'id': 2, 'name': 'Anika Desai', 'years': 1.5, 'level': 'Beginner', 'feedback': 'I came as a complete beginner and now I perform with confidence!', 'rating': 5},
        {'id': 3, 'name': 'Deepti Patel', 'years': 3, 'level': 'Advanced', 'feedback': 'The Guru-Shishya tradition here is authentic and deeply rooted.', 'rating': 5}
    ]
    return jsonify({'success': True, 'testimonials': testimonials_data}), 200

@app.errorhandler(404)
def page_not_found(error):
    return '<h1>404 - Page Not Found</h1>', 404

@app.errorhandler(500)
def server_error(error):
    return '<h1>500 - Server Error</h1>', 500

@app.context_processor
def inject_config():
    return {'site_name': 'S.I.T.A – School of Indian Traditional Arts', 'current_year': 2024, 'contact_email': 'info@sitaodissi.com', 'phone': '+91 98765 43210'}

if __name__ == '__main__':
    print("\n" + "="*60)
    print("S.I.T.A - School of Indian Traditional Arts")
    print("Flask Application Started WITH DATABASE INTEGRATION")
    print("="*60)
    print("\n[SERVER] http://localhost:5000")
    print("[DATABASE] sita_submissions.db (auto-created)")
    print("[API] View submissions: http://localhost:5000/api/submissions")
    print("[READY] Visit the website and explore Odissi dance!\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True, threaded=True)
