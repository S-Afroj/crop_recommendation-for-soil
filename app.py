from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load the trained model
model = joblib.load('model.pkl')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['GET', 'POST'])
def recommend():
    if request.method == 'POST':
        try:
            # Get form data
            N = float(request.form['nitrogen'])
            P = float(request.form['phosphorus'])
            K = float(request.form['potassium'])
            ph = float(request.form['ph'])
            rainfall = float(request.form['rainfall'])
            temperature = float(request.form['temperature'])
            humidity = float(request.form['humidity'])

            # Make prediction
            features = np.array([[N, P, K, ph, rainfall, temperature, humidity]])
            prediction = model.predict(features)[0]

            # Get crop information
            crop_info = get_crop_info(prediction)
            
            return render_template('result.html', 
                                crop=prediction,
                                info=crop_info,
                                N=N, P=P, K=K, ph=ph,
                                rainfall=rainfall, 
                                temperature=temperature,
                                humidity=humidity)
        
        except Exception as e:
            return render_template('form.html', error=str(e))
    
    return render_template('form.html')

def get_crop_info(crop_name):
    # Crop information database
    crop_db = {
        'Rice': {
            'description': 'Rice is a staple food for a large part of the world population. It grows well in warm and wet conditions.',
            'season': 'Kharif (June-September)',
            'water': 'High (1500-3000mm rainfall)',
            'soil': 'Clayey or loamy soil with good water retention'
        },
        'Wheat': {
            'description': 'Wheat is a cereal grain that is a worldwide staple food. It prefers cooler temperatures.',
            'season': 'Rabi (October-March)',
            'water': 'Moderate (500-800mm rainfall)',
            'soil': 'Well-drained loamy soil'
        },
        'Maize': {
            'description': 'Maize is a cereal grain first domesticated in Mexico. It is used as food, animal feed, and biofuel.',
            'season': 'Kharif (June-September)',
            'water': 'Moderate (600-1000mm rainfall)',
            'soil': 'Well-drained sandy loam to clay loam'
        },
        # Add information for other crops...
    }
    
    # Default information if crop not found
    default_info = {
        'description': 'This crop grows well in the provided soil and weather conditions.',
        'season': 'Varies based on local climate',
        'water': 'Moderate water requirements',
        'soil': 'Adaptable to various soil types'
    }
    
    return crop_db.get(crop_name, default_info)

if __name__ == '__main__':
    app.run(debug=True)