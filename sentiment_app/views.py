from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
import tensorflow as tf
import json
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import tokenizer_from_json

# Load model and tokenizer
model = tf.keras.models.load_model("srishti_amazon_review_project.h5")
with open("tokenizer.json") as f:
    tokenizer = tokenizer_from_json(f.read())


def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("predict")
    else:
        form = UserCreationForm()
    return render(request, "sentiment_app/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("predict")
    else:
        form = AuthenticationForm()
    return render(request, "sentiment_app/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required(login_url="/login/")
def predict_view(request):
    if request.method == "POST":
        user_input = request.POST.get("text", "").strip()

        if not user_input:
            return render(
                request,
                "sentiment_app/predict.html",
                {"error": "Please enter a review."},
            )

        seq = tokenizer.texts_to_sequences([user_input])
        padded = pad_sequences(seq, maxlen=100)
        prediction = model.predict(padded)

        prob = float(prediction[0][0])

        if prob >= 0.65:
            sentiment = "Positive"
        elif prob <= 0.35:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        return render(
            request,
            "sentiment_app/predict.html",
            {"sentiment": sentiment, "prob": f"{prob:.2f}"},
        )

    return render(request, "sentiment_app/predict.html")  # 👈 fix here
