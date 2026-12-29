
import os
import json
import uuid
from functools import wraps

from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session, send_file
)
from werkzeug.utils import secure_filename

from config import Config
from database.database import (
    init_db,
    save_analysis,
    get_user_analyses,
    get_analysis_by_id
)
from modules.auth import register_user, login_user
from modules.resume_parser import extract_resume_text
from modules.skill_extractor import extract_skills
from modules.skill_matcher import match_skills
from modules.report_generator import generate_report


app = Flask(__name__)
app.config.from_object(Config)

app.secret_key = Config.SECRET_KEY

os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
os.makedirs(Config.REPORT_FOLDER, exist_ok=True)
os.makedirs(os.path.dirname(Config.DATABASE), exist_ok=True)

init_db()


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please login to continue.", "warning")
            return redirect(url_for("login"))
        return function(*args, **kwargs)
    return wrapper


def get_analysis_lists(analysis):
    matched = json.loads(analysis["extracted_skills"] or "[]")
    missing = json.loads(analysis["missing_skills"] or "[]")
    suggestions = json.loads(analysis["suggestions"] or "[]")

    return matched, missing, suggestions


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        password = request.form.get("password", "")

        success, message = register_user(name, email, password)

        if success:
            flash(message, "success")
            return redirect(url_for("login"))

        flash(message, "danger")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "")
        password = request.form.get("password", "")

        success, user = login_user(email, password)

        if success:
            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]

            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))


@app.route("/dashboard")
@login_required
def dashboard():
    analyses = get_user_analyses(session["user_id"])

    return render_template(
        "dashboard.html",
        user_name=session.get("user_name"),
        analyses=analyses,
        total_analyses=len(analyses)
    )


@app.route("/analyzer", methods=["GET", "POST"])
@login_required
def analyzer():
    if request.method == "POST":
        job_role = request.form.get("job_role", "").strip()

        resume_file = request.files.get("resume")

        if not job_role:
            flash("Please select a job role.", "danger")
            return redirect(url_for("analyzer"))

        if resume_file is None or resume_file.filename == "":
            flash("Please upload your PDF resume.", "danger")
            return redirect(url_for("analyzer"))

        if not resume_file.filename.lower().endswith(".pdf"):
            flash("Only PDF files are allowed.", "danger")
            return redirect(url_for("analyzer"))

        original_name = secure_filename(resume_file.filename)

        if not original_name:
            flash("Invalid file name.", "danger")
            return redirect(url_for("analyzer"))

        unique_name = f"{uuid.uuid4().hex}_{original_name}"
        file_path = os.path.join(
            Config.UPLOAD_FOLDER,
            unique_name
        )

        resume_file.save(file_path)

        try:
            resume_text = extract_resume_text(file_path)

            if not resume_text:
                flash(
                    "No readable text found in this PDF. "
                    "Please upload a text-based PDF.",
                    "danger"
                )
                return redirect(url_for("analyzer"))

            resume_skills = extract_skills(resume_text)
            result = match_skills(resume_skills, job_role)

            save_analysis(
                session["user_id"],
                job_role,
                result["score"],
                json.dumps(result["matched_skills"]),
                json.dumps(result["missing_skills"]),
                json.dumps(result["suggestions"])
            )

            analyses = get_user_analyses(session["user_id"])
            latest_analysis = analyses[0]

            return redirect(
                url_for(
                    "results",
                    analysis_id=latest_analysis["id"]
                )
            )

        except Exception as error:
            app.logger.exception("Resume analysis failed")
            flash(f"Unable to analyze this PDF: {error}", "danger")
            return redirect(url_for("analyzer"))

        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    return render_template("analyzer.html")


@app.route("/results/<int:analysis_id>")
@login_required
def results(analysis_id):
    analysis = get_analysis_by_id(
        analysis_id,
        session["user_id"]
    )

    if analysis is None:
        flash("Analysis not found.", "danger")
        return redirect(url_for("history"))

    matched, missing, suggestions = get_analysis_lists(analysis)

    return render_template(
        "results.html",
        analysis=analysis,
        matched_skills=matched,
        missing_skills=missing,
        suggestions=suggestions
    )


@app.route("/history")
@login_required
def history():
    analyses = get_user_analyses(session["user_id"])

    return render_template(
        "history.html",
        analyses=analyses
    )


@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        name = request.form.get("name", "").strip()

        if name:
            session["user_name"] = name
            flash("Profile name updated for this session.", "success")
        else:
            flash("Name cannot be empty.", "danger")

        return redirect(url_for("profile"))

    return render_template(
        "profile.html",
        user_name=session.get("user_name"),
        user_email=session.get("user_email")
    )


@app.route("/download-report/<int:analysis_id>")
@login_required
def download_report(analysis_id):
    analysis = get_analysis_by_id(
        analysis_id,
        session["user_id"]
    )

    if analysis is None:
        flash("Analysis not found.", "danger")
        return redirect(url_for("history"))

    matched, missing, suggestions = get_analysis_lists(analysis)

    report_path = os.path.join(
        Config.REPORT_FOLDER,
        f"report_{session['user_id']}_{analysis_id}.pdf"
    )

    generate_report(
        report_path,
        session.get("user_name", "User"),
        analysis["job_role"],
        analysis["match_score"],
        matched,
        missing,
        suggestions
    )

    return send_file(
        report_path,
        as_attachment=True,
        download_name="SkillSync_Analysis_Report.pdf"
    )


if __name__ == "__main__":
    app.run(debug=True)
