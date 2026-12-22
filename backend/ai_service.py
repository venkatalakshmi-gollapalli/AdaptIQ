"""OpenRouter-powered AI features for AdaptIQ, with offline fallbacks."""
import json
import os
import re

import requests
from dotenv import load_dotenv

load_dotenv()
CHAT_URL = "https://openrouter.ai/api/v1/chat/completions"
TIMEOUT = (10, 90)


def _api_key():
    return os.getenv("OPENROUTER_API_KEY", "").strip()


def ai_enabled():
    return bool(_api_key())


def get_model_id():
    return os.getenv("OPENROUTER_MODEL", "openrouter/free").strip() or "openrouter/free"


def _ask(system_prompt, user_prompt, max_tokens=700):
    key = _api_key()
    if not key:
        return None
    try:
        response = requests.post(
            CHAT_URL,
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "X-Title": "AdaptIQ AI Tutor",
            },
            json={
                "model": get_model_id(),
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.3,
                "max_tokens": max_tokens,
            },
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        result = response.json()
        return (result["choices"][0]["message"].get("content") or "").strip()
    except Exception as exc:
        print(f"OpenRouter AI error: {exc}")
        return None


def _parse_json(raw):
    if not raw:
        return None
    cleaned = re.sub(r"^```(?:json)?|```$", "", raw.strip(), flags=re.I).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, flags=re.S)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                return None
    return None


def evaluate_descriptive(question, sample_answer, student_answer, topic):
    prompt = f"""Evaluate this beginner student's answer fairly.
Topic: {topic}
Question: {question}
Reference answer: {sample_answer}
Student answer: {student_answer}

Return valid JSON only with keys: score (integer 0-100), correct (boolean),
feedback (one or two simple sentences), missing_points (array of short strings),
improvement_tip (one simple sentence). Accept equivalent wording; do not require
exact phrasing. Do not reward unrelated content."""
    data = _parse_json(_ask(
        "You are a patient, accurate tutor. Be encouraging. Output JSON only.", prompt, 450
    ))
    if isinstance(data, dict):
        try:
            score = max(0, min(100, int(data.get("score", 0))))
            return {
                "score": score,
                "is_correct": bool(data.get("correct", score >= 60)),
                "feedback": str(data.get("feedback", "Your answer has been evaluated.")),
                "missing_points": data.get("missing_points", [])[:5],
                "improvement_tip": str(data.get("improvement_tip", "Review the concept and try another example.")),
                "evaluation_mode": "AI",
            }
        except (TypeError, ValueError):
            pass

    stop = {"what", "which", "with", "from", "that", "this", "then", "than", "into", "when", "while", "your", "give", "explain", "write", "used", "use", "does", "are", "the", "and", "for", "can", "how"}
    def words(value):
        return {w for w in re.findall(r"[a-zA-Z_]+", (value or "").lower()) if len(w) > 2 and w not in stop}
    expected, supplied = words(sample_answer), words(student_answer)
    overlap = len(expected & supplied) / max(1, len(expected))
    score = min(100, round(overlap * 100))
    if len(supplied) < 3:
        score = min(score, 20)
    return {
        "score": score, "is_correct": score >= 60,
        "feedback": "Your answer includes several key ideas." if score >= 60 else "Your answer may be missing important points. Compare it with the reference explanation.",
        "missing_points": sorted(expected - supplied)[:5],
        "improvement_tip": "Add the key terms and explain the idea in your own words. This offline score is a basic keyword estimate, not a full AI judgement.",
        "evaluation_mode": "offline",
    }


def tutor_reply(message, context=None, mode="chat"):
    context = context or {}
    topic = str(context.get("topic", ""))[:120]
    mode_instructions = {
        "chat": "Answer the student's question clearly and conversationally.",
        "explain": "Teach the requested topic from beginner level. Use headings, simple steps, and a small example.",
        "code": "Help with programming. Explain the logic, provide runnable code when appropriate, and explain important lines. Ask which language only if it is unclear.",
        "quiz": "Create a short practice quiz on the requested topic. Include 5 questions, label the difficulty, and put the answer key after the questions so the student can try first.",
        "study_plan": "Create a practical personalized study plan with a short daily sequence, practice tasks, and revision advice.",
    }
    instruction = mode_instructions.get(mode, mode_instructions["chat"])
    prompt = f"Student message: {message}\nCurrent learning topic: {topic or 'Not selected'}\nTask: {instruction}\nUse clear beginner-friendly language and examples."
    answer = _ask(
        "You are AdaptIQ, a friendly AI learning tutor for programming, DBMS, DSA, web development, AI/ML, and computer science subjects. Be accurate, supportive, and age-appropriate.",
        prompt, 1200 if mode == "quiz" else 900,
    )
    if answer:
        return {"reply": answer, "mode": "OpenRouter AI", "model": get_model_id()}
    return {
        "reply": "Live AI is not available right now. Check that OPENROUTER_API_KEY is set in backend/.env, that your OpenRouter account can access the selected model, and that free-model usage is available. Your assessments and offline features can still be used.",
        "mode": "offline",
    }


def create_learning_recommendation(topic, weak_concepts, score):
    weak_concepts = weak_concepts or [topic]
    prompt = f"""Create a short study plan for a beginner.
Topic: {topic}; latest score: {score}%; concepts to improve: {weak_concepts}.
Return JSON only with keys title, summary, steps (array of 3 objects with heading and detail), encouragement."""
    data = _parse_json(_ask("You are an expert adaptive-learning coach. Output valid JSON only.", prompt, 700))
    if isinstance(data, dict) and isinstance(data.get("steps"), list):
        return data
    return {
        "title": f"Your {topic} improvement plan",
        "summary": f"Your latest score is {score}%. Focus on: {', '.join(weak_concepts)}.",
        "steps": [
            {"heading": "Review the core idea", "detail": f"Read a short explanation of {weak_concepts[0]} and write one example."},
            {"heading": "Practise", "detail": f"Answer practice questions about {topic} and explain why each answer is correct."},
            {"heading": "Check your understanding", "detail": "Retake the assessment and compare your new score with the previous attempt."},
        ],
        "encouragement": "Small, regular practice leads to steady improvement.",
    }
