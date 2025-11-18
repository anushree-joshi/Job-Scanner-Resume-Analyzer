from flask import Flask, render_template, request
from nlp.analyze import analyze_resume  # your existing analysis function
import os

app = Flask(__name__)
UPLOAD_FOLDER = "resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        resume_file = request.files["resume"]
        job_description = request.form["job_description"]

        if resume_file and job_description:
            resume_path = os.path.join(UPLOAD_FOLDER, resume_file.filename)
            resume_file.save(resume_path)

            # Analyze the resume
            results = analyze_resume(resume_path, job_description)
            return render_template("result.html", results=results)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
