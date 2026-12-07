
import json
import re
from pathlib import Path

import numpy as np
import tensorflow as tf
from flask import Flask, render_template, request
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import tokenizer_from_json

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "model"

app = Flask(__name__)

# Memuat model dan konfigurasi
model = tf.keras.models.load_model(
    MODEL_DIR / "model_bilstm.keras"
)

with open(MODEL_DIR / "tokenizer.json", "r", encoding="utf-8") as file:
    tokenizer = tokenizer_from_json(file.read())

with open(MODEL_DIR / "config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

max_len = config["max_len"]
nama_label = config["nama_label"]


def preprocess_text(text):
    """
    Pembersihan sementara.
    Nanti harus disamakan dengan preprocessing di Google Colab.
    """
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"@\w+", " ", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def predict_sentiment(text):
    cleaned_text = preprocess_text(text)

    sequence = tokenizer.texts_to_sequences([cleaned_text])
    padded = pad_sequences(
        sequence,
        maxlen=max_len,
        padding="post",
        truncating="post"
    )

    probabilities = model.predict(padded, verbose=0)[0]
    predicted_index = int(np.argmax(probabilities))

    return {
        "cleaned_text": cleaned_text,
        "sentiment": nama_label[str(predicted_index)]
        if str(predicted_index) in nama_label
        else nama_label[predicted_index],
        "confidence": float(probabilities[predicted_index]) * 100,
        "probabilities": {
            (nama_label[str(i)] if str(i) in nama_label else nama_label[i]):
            float(probabilities[i]) * 100
            for i in range(len(probabilities))
        }
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    comment = ""

    if request.method == "POST":
        comment = request.form.get("comment", "").strip()

        if comment:
            result = predict_sentiment(comment)

    return render_template(
        "index.html",
        result=result,
        comment=comment
    )


if __name__ == "__main__":
    app.run(debug=True)
