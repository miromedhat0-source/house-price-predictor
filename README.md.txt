# House Price Predictor

A machine learning project that predicts house prices in India. I built this as my final project. It took me about 4-5 days to complete.

## What I Did

- Cleaned messy real estate data (187,000+ rows)
- Made 5 plots to understand the data
- Trained 2 models (Linear Regression and Random Forest)
- Picked the better one (Random Forest)
- Made a simple web app so you can test it

## Dataset

I used the House Price dataset from Kaggle:
https://www.kaggle.com/datasets/juhibhojani/house-price

It has property listings from different cities in India.

## How It Works

1. You enter property details (location, size, bathrooms, etc.)
2. The model predicts the price
3. You get an estimated price in rupees

## Tech I Used

- Python
- Pandas and NumPy (for data cleaning)
- Scikit-learn (for training models)
- Matplotlib and Seaborn (for plots)
- Streamlit (for the web app)
## Backend & Frontend

Instead of building separate React and FastAPI applications, I used Streamlit as an all-in-one framework. It handles both the frontend (user interface) and backend (model predictions) in one Python file.

**How it works:**
- Frontend: The form where users enter property details
- Backend: When you click "Predict Price", the app sends the data to the model and returns the prediction
- Result: The predicted price is displayed on the screen

This approach allowed me to focus on the machine learning part while still building a complete working application.

## Note About the Model File

The trained model file (`models/house_price.pkl`) is 231 MB and exceeds GitHub's file size limit. You can re-train the model by running the notebook `notebooks/house_price_model.ipynb`, which will create the model file automatically.

## How to Run It

### Step 1: Install what you need

### Step 2: Run the app

### Step 3: Open your browser
Go to: http://localhost:8501

## Model Results

| Model | R² Score | MAE (rupees) |
|-------|----------|--------------|
| Linear Regression | 0.7178 | 4,569,127 |
| Random Forest | 0.9132 | 1,061,664 |

Random Forest was better. It can explain about 91% of the price variation.

## What I Learned

The hardest part was cleaning the data. The prices were in different formats (like "42 Lac" and "1.2 Cr") and I had to convert them all to numbers. The carpet area also had different units (sqft and sqm).

The most important feature for predicting price was carpet area, followed by location and number of bathrooms.

## Files in This Project

| File | What it is |
|------|------------|
| notebooks/house_price_model.ipynb | My main notebook with all the code |
| models/house_price.pkl | The trained model |
| models/locations.json | List of valid locations |
| app.py | The web app |
| requirements.txt | Python packages needed |

## Problems I Faced

- The dataset was messy (lots of missing values)
- Car parking data had text like "1 Open" that I had to clean
- The price column had "Lac" and "Cr" instead of plain numbers
- My first model (Linear Regression) wasn't very good

## What I'd Do Differently

If I had more time, I would:
- Try more models (XGBoost, etc.)
- Use more features from the dataset
- Make the web app look better

## About This Project

This was a student project. I'm still learning, so some parts could be better.

## References

- Dataset: Juhi Bhojani on Kaggle
- My class notes and materials
- Streamlit documentation
