from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load model and vectorizer
model = pickle.load(open("sentiment_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = ""
    color = ""

    if request.method == "POST":
        text = request.form["text"]

        if text.strip() != "":
            text_vector = vectorizer.transform([text])
            prediction = model.predict(text_vector)[0]

            if prediction.lower() == "positive":
                color = "green"
            elif prediction.lower() == "negative":
                color = "red"
            else:
                color = "orange"

    return render_template(
        "index.html",
        prediction=prediction,
        color=color
    )

if __name__ == "__main__":
    app.run(debug=True)