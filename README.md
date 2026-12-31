# BuffaloCow Vision

Classify cows and buffaloes from a webcam or an uploaded image. The interface supports English, Hindi, and Gujarati. Predictions run in the browser and images stay on your device.

## Run locally

Install the Python dependency with `python -m pip install -r requirements.txt`, then run `python app.py` and open http://localhost:5000.

For static hosting, serve the project directory with `python -m http.server 8000` and open http://localhost:8000. Keep the HTML, model, metadata, and weights in the same directory. Both setups need internet access to load TensorFlow.js and Teachable Machine from the CDN.

Use **Start Camera** and grant camera permission, or choose an image. Camera access requires localhost or HTTPS. **Flip Camera** requests the opposite camera when the device supports it.
