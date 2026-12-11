
from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_audio():

    if "audio" not in request.files:
        return jsonify({"message": "No audio file selected"}), 400

    file = request.files["audio"]

    if file.filename == "":
        return jsonify({"message": "Please select an audio file"}), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"message": "Invalid filename"}), 400

    file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    return jsonify({
        "message": "Audio uploaded successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True)
