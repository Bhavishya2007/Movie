from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained model and encoder
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('encoder.pkl', 'rb') as f:
    encoder = pickle.load(f)

@app.route('/')
def home():
    """Render the home page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Predict movie interest based on age and gender"""
    try:
        data = request.json
        age = float(data.get('age'))
        gender = int(data.get('gender'))
        
        # Validate input
        if age < 0 or age > 120:
            return jsonify({'error': 'Age must be between 0 and 120'}), 400
        if gender not in [0, 1]:
            return jsonify({'error': 'Gender must be 0 (Female) or 1 (Male)'}), 400
        
        # Make prediction
        prediction = model.predict([[age, gender]])
        predicted_interest = prediction[0]
        
        # Get prediction probability
        prediction_proba = model.predict_proba([[age, gender]])
        confidence = float(np.max(prediction_proba)) * 100
        
        return jsonify({
            'interest': predicted_interest,
            'confidence': round(confidence, 2),
            'age': age,
            'gender': 'Male' if gender == 1 else 'Female'
        })
    
    except ValueError:
        return jsonify({'error': 'Invalid input values'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/info')
def info():
    """Return model information"""
    return jsonify({
        'model': 'Decision Tree Classifier',
        'features': ['Age', 'Gender'],
        'classes': list(encoder.classes_),
        'training_accuracy': float(model.score(np.array([[8, 1], [18, 1], [26, 0]]), ['Animation', 'Action', 'Drama']))
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
