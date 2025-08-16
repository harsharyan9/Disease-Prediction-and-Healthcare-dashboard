from flask import Flask, render_template, request, redirect, url_for, session
from utils.auth import login_user, register_user, is_admin
import joblib, sqlite3, numpy as np, os

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route('/')
def home():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    user = login_user(request.form['username'], request.form['password'])
    if user:
        session['user'] = user['username']
        session['is_admin'] = user['is_admin']
        return redirect(url_for('dashboard'))
    return render_template('login.html', error="Invalid credentials")

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('home'))
    return render_template('dashboard.html', user=session['user'], admin=session.get('is_admin', False))

# Add disease prediction routes later

if __name__ == "__main__":
    app.run(debug=True)

@app.route('/predict/diabetes', methods=['GET', 'POST'])
def predict_diabetes():
    if request.method == 'POST':
        # Dummy input values
        preg = int(request.form['pregnancies'])
        glucose = int(request.form['glucose'])
        bp = int(request.form['bp'])
        skin = int(request.form['skin'])
        insulin = int(request.form['insulin'])
        bmi = float(request.form['bmi'])
        dpf = float(request.form['dpf'])
        age = int(request.form['age'])

        model = joblib.load('models/model_diabetes.pkl')
        prediction = model.predict([[preg, glucose, bp, skin, insulin, bmi, dpf, age]])[0]

        result = "Diabetic" if prediction == 1 else "Not Diabetic"
        return render_template('predict_diabetes.html', result=result)

    return render_template('predict_diabetes.html', result=None)


@app.route('/predict/heart', methods=['GET', 'POST'])
def predict_heart():
    if request.method == 'POST':
        age = int(request.form['age'])
        sex = int(request.form['sex'])
        cp = int(request.form['cp'])
        trestbps = int(request.form['trestbps'])
        chol = int(request.form['chol'])
        fbs = int(request.form['fbs'])
        restecg = int(request.form['restecg'])
        thalach = int(request.form['thalach'])
        exang = int(request.form['exang'])
        oldpeak = float(request.form['oldpeak'])
        slope = int(request.form['slope'])
        ca = int(request.form['ca'])
        thal = int(request.form['thal'])

        model = joblib.load('models/model_heart.pkl')
        prediction = model.predict([[age, sex, cp, trestbps, chol, fbs, restecg, thalach,
                                     exang, oldpeak, slope, ca, thal]])[0]

        result = "Heart Disease Detected" if prediction == 1 else "No Heart Disease"
        return render_template('predict_heart.html', result=result)

    return render_template('predict_heart.html', result=None)
