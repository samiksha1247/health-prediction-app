# Health Prediction Application

## Project Overview

This is a Flask-based Health Prediction Application developed as part of the Junior AI/ML Developer technical assessment.

The application allows users to manage patient records, store blood test results, and generate AI-based health predictions.

## Features

* Create Patient Records
* View Patient Records
* Delete Patient Records
* Search Patients
* Filter Predictions
* SQLite Database Storage
* AI-Based Health Prediction
* Responsive Bootstrap User Interface

## Technologies Used

* Python
* Flask
* SQLite
* SQLAlchemy
* Bootstrap 5
* HTML/CSS

## Project Structure

HealthPredictionApp/

├── app.py

├── models.py

├── requirements.txt

├── README.md

├── instance/

│ └── database.db

├── ml/

│ └── predictor.py

├── templates/

│ ├── index.html

│ ├── add_patient.html

│ └── patients.html

└── static/

## Installation

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to project folder

cd HealthPredictionApp

3. Create virtual environment

python -m venv venv

4. Activate virtual environment

Windows:

venv\Scripts\activate

5. Install dependencies

pip install -r requirements.txt

6. Run application

python app.py

## Database

SQLite database is used for persistent storage.

Database file:

instance/database.db

## Author

Samiksha Sathe
