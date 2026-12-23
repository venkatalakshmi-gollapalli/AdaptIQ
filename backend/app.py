"""AdaptIQ Flask application."""
import os
from pathlib import Path
from flask import Flask, jsonify, request, render_template, session, redirect, url_for
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
from dotenv import load_dotenv
from database import get_db_connection, create_tables, get_topics
from ai_service import ai_enabled, evaluate_descriptive, tutor_reply, create_learning_recommendation

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
PROJECT_DIR = BASE_DIR.parent
FRONTEND_DIR = PROJECT_DIR / "frontend"
app = Flask(__name__, template_folder=str(FRONTEND_DIR / "templates"),
            static_folder=str(FRONTEND_DIR / "static"), static_url_path="/static")
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-only-change-this-secret-key")
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")
CORS(app, supports_credentials=True)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            if request.path.startswith("/api/"):
                return jsonify({"error": "Please log in to continue."}), 401
            return redirect(url_for("login_page"))
        return view(*args, **kwargs)
    return wrapped

@app.after_request
def add_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "same-origin"
    return response

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/login")
def login_page():
    if session.get("user_id"):
        return redirect(url_for("frontend_page", page="dashboard.html"))
    return render_template("login.html")

@app.get("/api/me")
def current_user():
    if not session.get("user_id"):
        return jsonify({"authenticated": False})
    return jsonify({"authenticated": True, "user": {
        "id": session["user_id"], "full_name": session.get("full_name"),
        "email": session.get("email")
    }})

@app.post("/api/register")
def register():
    data = request.get_json(silent=True) or {}
    full_name = str(data.get("full_name", "")).strip()[:80]
    email = str(data.get("email", "")).strip().lower()[:254]
    password = str(data.get("password", ""))
    if not full_name or not email or "@" not in email:
        return jsonify({"error": "Enter your name and a valid email address."}), 400
    if len(password) < 8:
        return jsonify({"error": "Password must contain at least 8 characters."}), 400
    try:
        with get_db_connection() as connection:
            cursor = connection.execute(
                "INSERT INTO users(full_name, email, password_hash) VALUES(?,?,?)",
                (full_name, email, generate_password_hash(password))
            )
            user_id = cursor.lastrowid
    except Exception as exc:
        if "UNIQUE" in str(exc).upper():
            return jsonify({"error": "An account with this email already exists. Please log in."}), 409
        raise
    session.clear()
    session.update(user_id=user_id, full_name=full_name, email=email)
    return jsonify({"message": "Account created successfully.", "user": {"id": user_id, "full_name": full_name, "email": email}}), 201

@app.post("/api/login")
def login():
    data = request.get_json(silent=True) or {}
    email = str(data.get("email", "")).strip().lower()
    password = str(data.get("password", ""))
    with get_db_connection() as connection:
        user = connection.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
    if not user or not check_password_hash(user["password_hash"], password):
        return jsonify({"error": "Incorrect email or password."}), 401
    session.clear()
    session.update(user_id=user["id"], full_name=user["full_name"], email=user["email"])
    return jsonify({"message": "Login successful.", "user": {"id": user["id"], "full_name": user["full_name"], "email": user["email"]}})

@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify({"message": "Logged out successfully."})

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "app": "AdaptIQ", "ai_enabled": ai_enabled()})

@app.get("/api/topics")
@login_required
def topics():
    return jsonify(get_topics())

@app.get("/api/courses")
@login_required
def courses():
    """Return courses and their topics, including available practice-question counts."""
    with get_db_connection() as connection:
        course_rows = connection.execute(
            "SELECT course_id, course_name, description FROM courses ORDER BY course_name"
        ).fetchall()
        result = []
        for course in course_rows:
            topic_rows = connection.execute(
                """SELECT ct.topic_name,
                          (SELECT COUNT(*) FROM questions q WHERE q.topic=ct.topic_name) AS question_count
                   FROM course_topics ct WHERE ct.course_id=? ORDER BY ct.topic_name""",
                (course["course_id"],)
            ).fetchall()
            result.append({
                "course_id": course["course_id"],
                "course_name": course["course_name"],
                "description": course["description"],
                "topics": [dict(row) for row in topic_rows],
            })
    return jsonify(result)

@app.get("/api/questions")
@login_required
def get_questions():
    topic = request.args.get("topic", "").strip()
    if not topic:
        return jsonify({"error": "Please provide a topic."}), 400
    with get_db_connection() as connection:
        rows = connection.execute(
            """SELECT id, topic, question_type, question, option_a, option_b,
                      option_c, option_d, correct_answer, sample_answer,
                      difficulty, concept_tag, misconception_tag
               FROM questions WHERE topic = ? ORDER BY
               CASE WHEN question_type='MCQ' THEN 0 ELSE 1 END, id""",
            (topic,)
        ).fetchall()
    if not rows:
        return jsonify({"error": "No questions found for this topic."}), 404
    return jsonify([dict(row) for row in rows])

@app.post("/api/evaluate")
@login_required
def evaluate():
    data = request.get_json(silent=True) or {}
    question_id = data.get("question_id")
    answer = str(data.get("answer", "")).strip()
    if not question_id or not answer:
        return jsonify({"error": "question_id and answer are required."}), 400
    with get_db_connection() as connection:
        question = connection.execute(
            "SELECT * FROM questions WHERE id = ?", (question_id,)
        ).fetchone()
    if not question:
        return jsonify({"error": "Question not found."}), 404
    if question["question_type"] == "MCQ":
        selected = answer.upper()
        correct = selected == (question["correct_answer"] or "").upper()
        result = {
            "score": 100 if correct else 0,
            "is_correct": correct,
            "feedback": "Correct! Well done." if correct else "Not quite. Review the explanation and try a similar question.",
            "missing_points": [] if correct else [question["misconception_tag"] or question["concept_tag"] or "Review this concept"],
            "improvement_tip": question["sample_answer"] or "Review the concept and practise another example.",
            "evaluation_mode": "rule-based",
        }
    else:
        result = evaluate_descriptive(
            question["question"], question["sample_answer"] or "",
            answer, question["topic"]
        )
    return jsonify(result)


@app.post("/api/analyze")
@login_required
def analyze():
    try:
        data = request.get_json(silent=True) or {}

        topic = str(data.get("topic", "")).strip()
        responses = data.get("responses", [])

        student_name = (
            str(session.get("full_name", "Learner")).strip()[:80]
            or "Learner"
        )
        user_id = session.get("user_id")

        if not topic:
            return jsonify({"error": "Please provide a topic."}), 400

        if not isinstance(responses, list) or not responses:
            return jsonify({"error": "Assessment responses are missing."}), 400

        detailed = []
        points = []
        mcq_total = 0
        mcq_correct = 0
        weak = {}

        # Evaluate every submitted answer using the database.
        with get_db_connection() as connection:

            for item in responses:

                if not isinstance(item, dict):
                    continue

                question_id = item.get("question_id")
                answer = str(item.get("answer", "")).strip()

                if not question_id:
                    continue

                question = connection.execute(
                    "SELECT * FROM questions WHERE id = ?",
                    (question_id,)
                ).fetchone()

                if not question:
                    continue

                question_type = question["question_type"] or "MCQ"

                if question_type == "MCQ":

                    mcq_total += 1

                    correct = (
                        answer.upper()
                        == (question["correct_answer"] or "").upper()
                    )

                    mcq_correct += int(correct)

                    result = {
                        "score": 100 if correct else 0,
                        "is_correct": correct,
                        "feedback": (
                            "Correct! Well done."
                            if correct
                            else "Review this concept and try again."
                        ),
                        "missing_points": (
                            []
                            if correct
                            else [
                                question["misconception_tag"]
                                or question["concept_tag"]
                                or "Review this concept"
                            ]
                        ),
                        "improvement_tip": (
                            question["sample_answer"] or
                            "Review the concept and practise again."
                        ),
                        "evaluation_mode": "rule-based"
                    }

                
                else:
                    # Reuse the evaluation already completed by /api/evaluate.
                    result = {
                        "score": item.get("score", 0),
                        "is_correct": item.get("is_correct", False),
                        "feedback": item.get(
                            "feedback", "Your answer has been evaluated."
                        ),
                        "missing_points": [],
                        "improvement_tip": (
                            "Review the reference answer and practise this concept."
                        ),
                        "evaluation_mode": "previous evaluation"
                    }


                score = max(
                    0,
                    min(100, int(result.get("score", 0)))
                )

                is_correct = bool(
                    result.get("is_correct", score >= 60)
                )

                feedback = str(
                    result.get("feedback", "Answer evaluated.")
                )

                concept = (
                    question["concept_tag"]
                    or question["topic"]
                )

                points.append(score)

                if concept not in weak:
                    weak[concept] = {
                        "scores": [],
                        "topic": question["topic"],
                        "misconceptions": []
                    }

                weak[concept]["scores"].append(score)

                if not is_correct and question["misconception_tag"]:
                    weak[concept]["misconceptions"].append(
                        question["misconception_tag"]
                    )

                detailed.append({
                    "question_id": question["id"],
                    "question": question["question"],
                    "question_type": question_type,
                    "answer": answer,
                    "concept_tag": concept,
                    "score": score,
                    "is_correct": is_correct,
                    "feedback": feedback,
                    "missing_points": result.get("missing_points", []),
                    "improvement_tip": result.get("improvement_tip", ""),
                    "evaluation_mode": result.get(
                        "evaluation_mode", "offline"
                    )
                })

            if not detailed:
                return jsonify({
                    "error": "No valid assessment answers were received."
                }), 400

            overall_score = round(sum(points) / len(points))

            mcq_score = (
                round((mcq_correct / mcq_total) * 100)
                if mcq_total else 0
            )

            concept_results = []

            for concept, info in weak.items():

                percentage = round(
                    sum(info["scores"]) / len(info["scores"])
                )

                concept_results.append({
                    "concept": concept,
                    "percentage": percentage,
                    "topic": info["topic"],
                    "misconceptions": list(
                        dict.fromkeys(info["misconceptions"])
                    )
                })

            concept_results.sort(
                key=lambda item: item["percentage"]
            )

            weak_concepts = [
                item["concept"]
                for item in concept_results
                if item["percentage"] < 70
            ]

            if overall_score >= 80:
                status = "Strong"
                message = (
                    "You have a good understanding of the assessed concepts."
                )
            elif overall_score >= 50:
                status = "Developing"
                message = (
                    "You are making progress. Practise the concepts "
                    "with lower scores."
                )
            else:
                status = "Needs Support"
                message = (
                    "Review the fundamentals and use the recommended "
                    "practice plan."
                )

            # Ensure the assessment response table has the required columns.
            connection.execute("""
                CREATE TABLE IF NOT EXISTS assessment_responses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    attempt_id INTEGER,
                    question_id INTEGER,
                    answer TEXT,
                    is_correct INTEGER,
                    awarded_score REAL DEFAULT 0,
                    feedback TEXT
                )
            """)

            existing_columns = {
                row["name"]
                for row in connection.execute(
                    "PRAGMA table_info(assessment_responses)"
                ).fetchall()
            }

            required_columns = {
                "attempt_id": "INTEGER",
                "question_id": "INTEGER",
                "answer": "TEXT",
                "is_correct": "INTEGER",
                "awarded_score": "REAL DEFAULT 0",
                "feedback": "TEXT"
            }

            for column, definition in required_columns.items():
                if column not in existing_columns:
                    connection.execute(
                        f"ALTER TABLE assessment_responses "
                        f"ADD COLUMN {column} {definition}"
                    )

            # Save the assessment attempt.
            cursor = connection.execute(
                """
                INSERT INTO assessment_attempts
                (student_name, user_id, topic, score, total_questions)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    student_name,
                    user_id,
                    topic,
                    overall_score,
                    len(detailed)
                )
            )

            attempt_id = cursor.lastrowid

            # Save each answer.
            for item in detailed:

                connection.execute(
                    """
                    INSERT INTO assessment_responses
                    (attempt_id, question_id, answer,
                     is_correct, awarded_score, feedback)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        attempt_id,
                        item["question_id"],
                        item["answer"],
                        (
                            None
                            if item["question_type"] == "Descriptive"
                            else int(item["is_correct"])
                        ),
                        item["score"],
                        item["feedback"]
                    )
                )

        # Generate a recommendation after saving the assessment.
        try:
            recommendation = create_learning_recommendation(
                topic,
                weak_concepts or [topic],
                overall_score
            )
        except Exception:
            app.logger.exception(
                "Learning recommendation generation failed"
            )

            recommendation = {
                "title": f"Your {topic} improvement plan",
                "summary": f"Your latest score is {overall_score}%.",
                "steps": [
                    {
                        "heading": "Review the concepts",
                        "detail": f"Revise the important concepts in {topic}."
                    },
                    {
                        "heading": "Practise",
                        "detail": "Answer more practice questions."
                    },
                    {
                        "heading": "Try again",
                        "detail": "Take another assessment to check your progress."
                    }
                ],
                "encouragement": "Keep practising. You are making progress."
            }

        return jsonify({
            "attempt_id": attempt_id,
            "topic": topic,
            "score": overall_score,
            "mcq_score": mcq_score,
            "status": status,
            "message": message,
            "concept_results": concept_results,
            "weak_concepts": weak_concepts,
            "details": detailed,
            "recommendation": recommendation,
            "ai_enabled": ai_enabled()
        }), 200

    except Exception as error:
        app.logger.exception("Assessment analysis failed")

        return jsonify({
            "error": "Unable to complete assessment analysis.",
            "details": str(error)
        }), 500


@app.get("/api/progress")
@login_required
def progress():
    with get_db_connection() as connection:
        attempts = connection.execute(
            "SELECT id, topic, score, total_questions, created_at FROM assessment_attempts WHERE user_id=? ORDER BY id DESC",
            (session.get("user_id"),)
        ).fetchall()
        concepts = connection.execute("""
            SELECT q.topic, q.concept_tag, AVG(ar.awarded_score) AS average_score,
                   COUNT(*) AS practice_count
            FROM assessment_responses ar
            JOIN questions q ON q.id=ar.question_id
            JOIN assessment_attempts aa ON aa.id=ar.attempt_id
            WHERE aa.user_id=?
            GROUP BY q.topic, q.concept_tag ORDER BY q.topic, q.concept_tag
        """, (session.get("user_id"),)).fetchall()
    attempt_list = [dict(row) for row in attempts]
    concept_list = [dict(row) for row in concepts]
    overall = round(sum(x["score"] for x in attempt_list) / len(attempt_list)) if attempt_list else 0
    return jsonify({"overall_progress": overall, "attempts": attempt_list, "concepts": concept_list})

@app.get("/api/learning-path")
@login_required
def learning_path():
    topic = request.args.get("topic", "Loops").strip() or "Loops"
    with get_db_connection() as connection:
        latest = connection.execute(
            "SELECT score FROM assessment_attempts WHERE topic=? AND user_id=? ORDER BY id DESC LIMIT 1",
            (topic, session.get("user_id"))
        ).fetchone()
    score = int(latest["score"]) if latest else 0
    weak = [topic] if not latest or score < 70 else []
    plan = create_learning_recommendation(topic, weak, score)
    return jsonify(plan)

@app.post("/api/chat")
@login_required
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 2000:
        return jsonify({"error": "Please keep your message under 2000 characters."}), 400
    mode = str(data.get("mode", "chat")).strip().lower()
    if mode not in {"chat", "explain", "code", "quiz", "study_plan"}:
        mode = "chat"
    return jsonify(tutor_reply(message, data.get("context", {}), mode))

# Frontend pages live separately from backend application code.
@app.get("/<page>")
def frontend_page(page):
    protected_pages = {"dashboard.html", "assessment.html", "analysis.html",
                       "learning-path.html", "progress.html"}
    allowed = protected_pages | {"index.html", "login.html"}
    if page not in allowed:
        return jsonify({"error": "Not found"}), 404
    if page in protected_pages and not session.get("user_id"):
        return redirect(url_for("login_page"))
    return render_template(page)

if __name__ == "__main__":
    create_tables()
    host = os.getenv("FLASK_HOST", "127.0.0.1")
    port = int(os.getenv("FLASK_PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host=host, port=port, debug=debug)
