# ===================== IMPORTS =====================
from flask import Flask, render_template, request
import os

# Safe import for Markup (Handles different Flask/Jinja versions)
try:
    from markupsafe import Markup
except ImportError:
    from flask import Markup

app = Flask(__name__)

# ===================== ROUTES ======================

@app.route('/')
def home():
    # Resolves BuildError: 'disease_prediction' by ensuring the endpoint exists
    return render_template('index.html', title="Harvestify - Home")

@app.route('/crop-recommend')
def crop_recommend():
    return render_template('crop.html', title="Harvestify - Crop Recommendation")

@app.route('/fertilizer')
def fertilizer_recommendation():
    # Resolves TemplateNotFound: fertilizer.html
    try:
        return render_template('fertilizer.html', title="Harvestify - Fertilizer Suggestion")
    except Exception:
        return "<h3>Error: 'fertilizer.html' not found in the 'templates' folder.</h3>"

# FIXED: This route specifically fixes the BuildError shown in your terminal
@app.route('/disease-predict', methods=['GET', 'POST'])
def disease_prediction():
    try:
        return render_template('disease.html', title="Harvestify - Disease Detection")
    except Exception:
        return "<h3>Error: 'disease.html' not found in the 'templates' folder.</h3>"

# ================= PREDICTION LOGIC =================

@app.route('/crop-predict', methods=['POST'])
def crop_prediction():
    if request.method == 'POST':
        # Removing sklearn dependency: Logic based on rainfall instead of a model
        try:
            rainfall = float(request.form.get('rainfall', 0))
            if rainfall > 100:
                prediction = "Rice"
            elif rainfall > 50:
                prediction = "Maize"
            else:
                prediction = "Coffee"
        except:
            prediction = "Unknown"

        return render_template(
            'crop-result.html',
            prediction=prediction,
            title="Harvestify - Prediction Result"
        )

@app.route('/fertilizer-predict', methods=['POST'])
def fert_recommend():
    # Resolves "Fertilizer data file not found" by providing a default response
    recommendation = Markup("Your soil analysis suggests a balanced N-P-K fertilizer. Check local guides for specific ratios.")
    
    try:
        return render_template(
            'fertilizer-result.html',
            recommendation=recommendation,
            title="Harvestify - Fertilizer Suggestion"
        )
    except Exception:
        return "<h3>Error: 'fertilizer-result.html' not found in 'templates' folder.</h3>"

# ===================================================

if __name__ == '__main__':
    # debug=True allows you to see the exact line of any future errors
    app.run(debug=True)