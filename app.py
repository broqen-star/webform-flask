from flask import Flask, request, render_template, redirect, url_for
from werkzeug.utils import secure_filename
import csv
import os
from datetime import datetime

app = Flask(__name__)
app = Flask(__name__, static_folder="uploads")

UPLOAD_DIR = "uploads"
CSV_FILE = "data.csv"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.route("/")
def form():
    return render_template("form.html")

@app.route("/submit", methods=["POST"])
def submit():
    title = request.form.get("title")
    description = request.form.get("description")
    reason = request.form.get("reason")
    department = request.form.get("department")
    name = request.form.get("name")

    image = request.files.get("image")
    image_filename = ""

    if image and image.filename:
        image_filename = datetime.now().strftime("%Y%m%d-%H%M%S_") + secure_filename(image.filename)
        image.save(os.path.join(UPLOAD_DIR, image_filename))

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    with open(CSV_FILE, "a", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([title, description, reason, department, name, image_filename, created_at])

    return redirect(url_for("list_csv"))

@app.route("/list")
def list_csv():
    rows = []
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, encoding="utf-8") as f:
            reader = csv.reader(f)
            for r in reader:
                rows.append({
                    "title": r[0],
                    "description": r[1],
                    "reason": r[2],
                    "department": r[3],
                    "name": r[4],
                    "image": r[5],
                    "created_at": r[6]
                })

    return render_template("list.html", rows=rows)

@app.route("/delete", methods=["POST"])
def delete():
    row_id = int(request.form.get("row_id"))

    rows = []
    with open(CSV_FILE, encoding="utf-8") as f:
        rows = list(csv.reader(f))

    if 0 <= row_id < len(rows):
        rows.pop(row_id)

        with open(CSV_FILE, "w", newline='', encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(rows)

    return redirect("/list")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
