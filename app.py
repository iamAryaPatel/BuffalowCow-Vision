from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    # Renders a page that uses TensorFlow.js in the browser to run the Teachable Machine model.
    # The webcam stays on the client; nothing is uploaded.
    return render_template("index.html")

if __name__ == "__main__":
    # Run on localhost:5000
    app.run(host="127.0.0.1", port=5000, debug=True)
