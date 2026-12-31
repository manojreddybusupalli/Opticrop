from flask import Blueprint, render_template, request
from app import model
from app.core.prediction import make_prediction

bp = Blueprint('routes', __name__)

@bp.route('/')
def home():
    return render_template('home.html')

@bp.route('/about')
def about():
    return render_template('about.html')

@bp.route('/findyourcrop')
def findyourcrop():
    return render_template('findyourcrop.html')

@bp.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return render_template(
            'findyourcrop.html',
            prediction_text="Model not found! Please run train_model.py first."
        )

    try:
        N = int(request.form['N'])
        P = int(request.form['P'])
        K = int(request.form['K'])
        temperature = float(request.form['temperature'])
        humidity = float(request.form['humidity'])
        ph = float(request.form['ph'])
        rainfall = float(request.form['rainfall'])

        prediction = make_prediction(model, N, P, K, temperature, humidity, ph, rainfall)

        return render_template(
            'findyourcrop.html',
            prediction_text=f"The Best Crop for  Given Conditions is {prediction}"
        )

    except Exception as e:
        return render_template(
            'findyourcrop.html',
            prediction_text=f"Error: {str(e)}"
        )
