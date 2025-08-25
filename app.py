from flask import Flask, request, redirect, render_template
import boto3, os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# S3 config
BUCKET_NAME = "my-flask-image-bucket"
s3 = boto3.client("s3")

@app.route("/")
def index():
    # List objects in S3
    objects = s3.list_objects_v2(Bucket=BUCKET_NAME)
    images = []
    if "Contents" in objects:
        for obj in objects["Contents"]:
            images.append(f"https://{BUCKET_NAME}.s3.amazonaws.com/{obj['Key']}")
    return render_template("index.html", images=images)

@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return "No file uploaded", 400

    file = request.files["file"]
    if file.filename == "":
        return "Empty filename", 400

    filename = secure_filename(file.filename)
    s3.upload_fileobj(file, BUCKET_NAME, filename)

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)