# Sentiment Analysis on Product Reviews

[![Python](https://img.shields.io/badge/python-3.12-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/django-4.2-green)](https://www.djangoproject.com/)
[![TensorFlow](https://img.shields.io/badge/tensorflow-2.x-orange)](https://www.tensorflow.org/)

## Overview

**Sentiment Analysis on Product Reviews** is a Django web application that classifies product reviews as **Positive, Negative, or Neutral** using a deep learning model. The application provides a simple interface for users to input reviews and view predicted sentiments in real time.

The model achieves **78% accuracy** on the test dataset, demonstrating practical NLP deployment in full-stack applications.

---

## Features

* **Review Sentiment Classification**: Predicts whether a review is positive, negative, or neutral.
* **Real-Time Prediction**: Users can input reviews via the web interface and receive instant predictions.
* **User Authentication**: Secure login and registration implemented using Django's authentication system.
* **Tokenizer & Sequence Padding**: Processes text inputs for consistent model predictions.

---

## Tech Stack

* **Backend**: Django, Python
* **Machine Learning**: TensorFlow/Keras, NumPy, NLTK
* **Frontend**: HTML, Bootstrap / Tailwind CSS
* **Database**: SQLite (via Django ORM)

---

## Installation

1. **Clone the repository**:

```bash
git clone https://github.com/your-username/sentiment-analysis-reviews.git
cd sentiment-analysis-reviews
```

2. **Create a virtual environment and activate it**:

```bash
python3 -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows
```

3. **Install dependencies**:

```bash
pip install -r requirements.txt
```

4. **Run migrations**:

```bash
python manage.py migrate
```

5. **Start the development server**:

```bash
python manage.py runserver
```

6. Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

---

## Usage

1. Register or login to the application.
2. Enter a product review in the input field.
3. Click **Predict** to see whether the review is Positive, Negative, or Neutral.

---

## Project Structure

```
sentiment_analysis_reviews/
│
├── manage.py
├── requirements.txt
├── model/                     # Trained sentiment analysis model
│   └── srishti_amazon_review_project.h5
├── templates/                 # HTML templates
│   ├── login.html
│   ├── register.html
│   └── predict.html
├── static/                    # CSS, JS files
└── sentiment_app/             # Django app
    ├── views.py
    ├── forms.py
    └── ...
```

---

## Future Improvements

* Deploy the app on free hosting platforms like **Render** or **PythonAnywhere**.
* Improve accuracy using more advanced models (e.g., BERT or LSTM with attention).
* Add multi-language support for product reviews.

---

## License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

---
