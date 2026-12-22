# AdaptIQ — AI-Powered Personalized Learning System

AdaptIQ is a Flask + SQLite personalized learning application. The project is organized into separate **frontend** and **backend** folders.

## Project structure

```text
AdaptIQ_AI_Project/
├── frontend/
│   ├── templates/              # HTML pages
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── assessment.html
│   │   ├── analysis.html
│   │   ├── learning-path.html
│   │   └── progress.html
│   └── static/
│       ├── css/style.css
│       └── js/script.js
├── backend/
│   ├── app.py                  # Flask routes and REST API
│   ├── ai_service.py           # OpenRouter integration and fallback logic
│   ├── database.py             # SQLite database functions
│   ├── init_db.py
│   ├── seed_data.py
│   ├── extended_topics.py       # Additional Python topic questions
│   ├── adaptiq.db              # Question bank and saved progress
│   ├── requirements.txt
│   └── .env.example
├── run_windows.bat
├── run_unix.sh
└── README.md
```

## Run on Windows

1. Extract the ZIP and open the `AdaptIQ_AI_Project` folder in VS Code.
2. Open a terminal in the project root.
3. Create and activate a virtual environment, then install backend dependencies:

   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r backend/requirements.txt
   ```

4. Copy `backend/.env.example` to `backend/.env`. To enable live AI, add your own key:

   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key
   OPENROUTER_MODEL=openrouter/free
   FLASK_SECRET_KEY=replace_with_a_long_random_secret
   ```

5. Initialize the database and start the app:

   ```bash
   cd backend
   python init_db.py
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in your browser. Alternatively, run `run_windows.bat` from the project root; it automates setup and launch.

## Run on macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
cp backend/.env.example backend/.env
cd backend
python init_db.py
python app.py
```

Then visit `http://127.0.0.1:5000`. You can also run `./run_unix.sh` from the project root.

## OpenRouter AI integration

1. Create an API key in your OpenRouter account.
2. Add it to `OPENROUTER_API_KEY` in `backend/.env`. Keep this file private.
3. Set `OPENROUTER_MODEL=openrouter/free` to route requests to an available free model.
4. Restart the Flask application after changing the environment file.

The key is used only by the Flask backend and is never sent to browser JavaScript. AI features include the AI Tutor, topic explanations, programming help, quiz generation, study-plan generation, descriptive-answer evaluation, and personalized learning recommendations. Without a key, the app continues to provide offline assessment feedback and fallback learning plans. Free model availability, quotas, and provider routing can change and are subject to OpenRouter's current limits. Never commit or share `backend/.env`.

## Features

- Topic-based assessments with MCQ and descriptive questions.
- Automated MCQ checking and descriptive-answer evaluation.
- AI Tutor and personalized study recommendations.
- Concept-wise analysis, learning gaps, and misconception indicators.
- Assessment history and progress tracking.
- Responsive frontend with a persistent SQLite database.

## Login and registration
- Open the website and choose **Login / Sign Up**.
- Create an account with your name, email, and a password of at least 8 characters.
- Passwords are stored as secure password hashes; learning assessment history is associated with the signed-in account.
- The dashboard and learning APIs require a signed-in session.

## Multi-course learning catalogue
The dashboard includes 10 courses: Python Programming, Java Programming, C Programming, C++ Programming, JavaScript, Web Development, SQL and DBMS, Data Structures, AI and Machine Learning, and Operating Systems. The catalogue contains 43 topics in total. Each topic has a practice question set, and the original Python question bank is preserved. Run `python backend/init_db.py` to create/update the course catalogue and seed any missing questions without deleting existing records.

## Logout confirmation
The dashboard and other signed-in pages ask for confirmation before sending the logout request. Choosing Cancel keeps the current session active.

