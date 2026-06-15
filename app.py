from flask import Flask, render_template, request, redirect, send_from_directory
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route("/")
def home():
    files = os.listdir(app.config["UPLOAD_FOLDER"])
    return render_template("index.html", files=files)

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files["file"]

        if file:
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], file.filename))

        return redirect("/")

    return render_template("upload.html")

@app.route("/download/<filename>")
def download(filename):
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
        as_attachment=True
    )

@app.route("/delete/<filename>")
def delete(filename):
    os.remove(
        os.path.join(app.config["UPLOAD_FOLDER"], filename)
    )
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)