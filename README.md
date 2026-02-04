# Movie Interest Predictor - Flask Application

## Project Structure
```
movie_flask/
├── app.py                          # Flask application
├── model.py                        # Model training script
├── requirements.txt                # Python dependencies
├── Task_Dataset_Movie_Interests_DecisionTree.csv  # Dataset
├── model.pkl                       # Trained model (generated)
├── encoder.pkl                     # Label encoder (generated)
├── templates/
│   └── index.html                  # Frontend template
└── static/
    ├── style.css                   # Styling
    └── script.js                   # Frontend logic
```

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Model & Pickle Files
Run the model training script to create the pickle files:
```bash
python model.py
```

This will generate:
- `model.pkl` - Trained Decision Tree Classifier
- `encoder.pkl` - Label Encoder for movie interests

### 3. Run the Flask Application
```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Features

✨ **Movie Interest Prediction**
- Input your age and gender
- Get ML-powered movie preference predictions
- View prediction confidence scores

🎨 **Beautiful UI**
- Responsive design (works on desktop and mobile)
- Gradient backgrounds and smooth animations
- Real-time form validation

🤖 **Machine Learning**
- Decision Tree Classifier
- Trained on movie interest data
- Provides confidence scores for predictions

## API Endpoints

### GET `/`
Returns the main prediction page

### POST `/predict`
Make a prediction
- Request body: `{"age": 25, "gender": 1}`
- Response: `{"interest": "Action", "confidence": 85.5, "age": 25, "gender": "Male"}`

### GET `/info`
Get model information

## How to Use

1. Open http://localhost:5000 in your browser
2. Enter your age (0-120)
3. Select your gender (Male/Female)
4. Click "Predict Interest"
5. View your predicted movie interest and confidence score

## Model Details

- **Algorithm**: Decision Tree Classifier
- **Features**: Age, Gender
- **Target Classes**: Animation, Action, Drama
- **Training Data**: Movie interest preferences across different age groups and genders

Enjoy! 🎬
