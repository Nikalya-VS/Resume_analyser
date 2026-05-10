from flask import Flask, render_template, request, redirect, url_for, session
import fitz
import markdown
from analyse_pdf import analyse_resume

app = Flask(__name__)
app.secret_key = "your_secret_key"  # required for session

def extract_text_from_pdf(pdf_file):
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        pdf_file = request.files["resume"]
        job_description = request.form["job_description"]

        if pdf_file:
            resume_text = extract_text_from_pdf(pdf_file)
            analysis_text = analyse_resume(resume_text, job_description)

            # Convert Markdown → HTML
            result = markdown.markdown(analysis_text)

            # ✅ Store in session
            session["result"] = result

            # ✅ Redirect (IMPORTANT)
            return redirect(url_for("index"))

    # ✅ GET request (after redirect or refresh)
    result = session.pop("result", None)  # removes after one use

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)