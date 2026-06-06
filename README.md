# Sentiment Analysis Flask Web App

## Project Overview

This project is a Machine Learning based Sentiment Analysis Web Application developed using Python, Flask, Scikit-learn, HTML, and CSS.

The application analyzes user-entered text and predicts the sentiment as:

* Positive 😊
* Negative 😞
* Neutral 😐

## Features

* User-friendly web interface
* Sentiment prediction using Machine Learning
* Supports Positive, Negative, and Neutral classification
* Real-time sentiment analysis
* Flask-based web application

## Technologies Used

* Python
* Flask
* Scikit-learn
* Pandas
* HTML
* CSS

## Project Structure

sentiment-analysis-app/

├── app.py

├── model.py

├── dataset/

│ └── sentiment.csv

├── templates/

│ └── index.html

├── static/

│ └── style.css

├── sentiment_model.pkl

├── vectorizer.pkl

└── README.md

## How It Works

1. The dataset is used to train the Machine Learning model.
2. The trained model is stored in sentiment_model.pkl.
3. The text vectorizer is stored in vectorizer.pkl.
4. Users enter text through the web interface.
5. The model predicts whether the sentiment is Positive, Negative, or Neutral.

## How to Run

### Train the Model

python model.py

### Run the Application

python app.py

### Open in Browser

http://127.0.0.1:5000

## Sample Predictions

Input: I love this product

Output: Positive

Input: This is terrible

Output: Negative

Input: Today is Monday

Output: Neutral

## Future Enhancements

* Improve prediction accuracy
* Add sentiment confidence score
* Deploy the application online
* Use larger datasets
* Integrate advanced NLP models

## Author

K.Niharika
