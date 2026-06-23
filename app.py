import os, datetime, json
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
from dotenv import load_dotenv

# --- Load environment variables from .env ---
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET', 'change-this-secret')

# --- Flask-Mail Configuration ---
app.config['MAIL_SERVER'] = os.environ.get('MAIL_SERVER', 'smtp.oxcs.bluehost.com')
app.config['MAIL_PORT'] = int(os.environ.get('MAIL_PORT', 465))
app.config['MAIL_USE_TLS'] = os.environ.get('MAIL_USE_TLS', 'False') == 'True'
app.config['MAIL_USE_SSL'] = os.environ.get('MAIL_USE_SSL', 'True') == 'True'
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_USERNAME')

mail = Mail(app)

# --- Local storage for contact submissions ---
DATA_FILE = os.path.join(os.path.dirname(__file__), 'submissions.json')

def save_submission(data):
    items = []
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                items = json.load(f)
        except Exception:
            items = []
    items.append(data)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(items, f, indent=2, ensure_ascii=False)

# --- Routes ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message_text = request.form.get('message')

        # Save locally
        submission = {
            'name': name,
            'email': email,
            'phone': phone,
            'message': message_text,
            'timestamp': datetime.datetime.utcnow().isoformat() + 'Z'
        }
        save_submission(submission)

        # Send email
        try:
            msg = Message(
                subject=f"New Contact Form Submission from {name}",
                recipients=[os.environ.get('MAIL_RECIPIENT', 'support@xtratekinc.com')]
            )
            msg.body = f"""
Name: {name}
Email: {email}
Phone: {phone}
Message:
{message_text}
"""
            mail.send(msg)
            flash('Thank you! Your message has been sent successfully.', 'success')
        except Exception as e:
            print("Email sending failed:", e)
            flash('Message saved but email could not be sent. Please contact us directly.', 'warning')

        return redirect(url_for('contact'))

    return render_template('contact.html')

# --- P-Flo Product Page ---
@app.route('/pflo')
def pflo():
    return render_template('pflo.html')

# --- Dynamic Project Detail Pages ---
@app.route('/project/<slug>')
def project_detail(slug):
    return render_template(f'{slug}.html')

# --- Run Server ---
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
