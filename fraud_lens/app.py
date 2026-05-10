from flask import Flask, render_template, request, redirect

import joblib
import smtplib
import random

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

print("APP FILE WORKING")

# Load ML model
model = joblib.load('model.pkl')

# Feature Extraction

def extract_features(url):

    features = []

    features.append(len(url))
    features.append(1 if '@' in url else 0)
    features.append(1 if 'https' in url else 0)
    features.append(url.count('.'))
    features.append(1 if '-' in url else 0)

    return features


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/predict', methods=['POST'])
def predict():

    url = request.form['url']

    suspicious_keywords = [
        'login',
        'verify',
        'secure',
        'update',
        'bank',
        'paypal',
        'account',
        'signin'
    ]

    phishing_score = 0

    if len(url) > 100:
        phishing_score += 1

    if '@' in url:
        phishing_score += 1

    if url.count('.') > 4:
        phishing_score += 1

    if '-' in url:
        phishing_score += 1

    if url.startswith('http://'):
        phishing_score += 1

    for word in suspicious_keywords:
        if word in url.lower():
            phishing_score += 1

    features = extract_features(url)

    prediction = model.predict([features])

    if phishing_score >= 2:
        result = 'Phishing Website Detected'
        danger = 'High Risk'
        color = 'red'
        percentage = random.randint(75, 98)
    else:
        result = 'Legitimate Website'
        danger = 'Safe'
        color = 'green'
        percentage = random.randint(80, 99)

    return render_template(
        'result.html',
        result=result,
        url=url,
        danger=danger,
        percentage=percentage,
        color=color
    )

@app.route('/send_message', methods=['POST'])
def send_message():

    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    sender_email = "nikitaholimath15@gmail.com"
    sender_password = "mnpr ewef susy krba"

    receiver_email = "nikitaholimath15@gmail.com"

    subject = "New Contact Message from Smart Phish Website"

    body = f"""
    Name: {name}

    Email: {email}

    Message:
    {message}
    """

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    try:

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()

        server.login(sender_email, sender_password)

        server.sendmail(
            sender_email,
            receiver_email,
            msg.as_string()
        )

        server.quit()

        return '''
        <h1 style="text-align:center;color:green;margin-top:100px;">
            Message Sent Successfully!
        </h1>
        '''

    except Exception as e:

        return f'''
        <h1 style="text-align:center;color:red;margin-top:100px;">
            Error Sending Message
        </h1>

        <p>{e}</p>
        '''
    

if __name__ == '__main__':
    app.run(debug=True)