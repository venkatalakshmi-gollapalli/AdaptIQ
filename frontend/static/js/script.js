/* AdaptIQ frontend: assessments, analysis, adaptive path, progress and AI tutor. */
const API_BASE = window.location.origin.startsWith("http") ? window.location.origin : "http://127.0.0.1:5000";
const api = (path, options = {}) => fetch(`${API_BASE}${path}`, {
  credentials: "same-origin",
  headers: { "Content-Type": "application/json", ...(options.headers || {}) },
  ...options
}).then(response => {
  if (response.status === 401 && !window.location.pathname.endsWith("/login")) {
    window.location.href = "/login";
  }
  return response;
});
const readJSON = async response => {
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || "Something went wrong. Please try again.");
  return data;
};
const escapeHTML = value => String(value ?? "").replace(/[&<>"']/g, c => ({
  "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"
}[c]));
const selectedTopic = () => localStorage.getItem("selectedTopic") || "Variables";

function startLearning() {
  const features = document.getElementById("features");
  if (features) features.scrollIntoView({behavior:"smooth"});
  else window.location.href = "dashboard.html";
}
function startAssessment(topic) {
  localStorage.setItem("selectedTopic", topic);
  localStorage.removeItem("studentResponses");
  localStorage.removeItem("latestAnalysis");
  window.location.href = "assessment.html";
}

function setupAuthenticationUI() {
  const loginForm = document.getElementById("login-form");
  const registerForm = document.getElementById("register-form");
  if (loginForm && registerForm) {
    const loginTab = document.getElementById("show-login");
    const registerTab = document.getElementById("show-register");
    const title = document.getElementById("auth-title");
    const subtitle = document.getElementById("auth-subtitle");
    const message = document.getElementById("auth-message");
    const show = mode => {
      const registering = mode === "register";
      loginForm.hidden = registering;
      registerForm.hidden = !registering;
      loginTab.classList.toggle("active", !registering);
      registerTab.classList.toggle("active", registering);
      title.textContent = registering ? "Create your account" : "Welcome back";
      subtitle.textContent = registering ? "Join AdaptIQ and start your personalized learning journey." : "Sign in to continue learning with AdaptIQ.";
      message.textContent = "";
    };
    loginTab.addEventListener("click", () => show("login"));
    registerTab.addEventListener("click", () => show("register"));
    loginForm.addEventListener("submit", async event => {
      event.preventDefault(); message.textContent = "Signing in…";
      try {
        await readJSON(await api("/api/login", {method:"POST", body:JSON.stringify({
          email:document.getElementById("login-email").value,
          password:document.getElementById("login-password").value
        })}));
        window.location.href = "/dashboard.html";
      } catch (error) { message.textContent = error.message; }
    });
    registerForm.addEventListener("submit", async event => {
      event.preventDefault(); message.textContent = "Creating your account…";
      try {
        await readJSON(await api("/api/register", {method:"POST", body:JSON.stringify({
          full_name:document.getElementById("register-name").value,
          email:document.getElementById("register-email").value,
          password:document.getElementById("register-password").value
        })}));
        window.location.href = "/dashboard.html";
      } catch (error) { message.textContent = error.message; }
    });
  }
  const nav = document.querySelector(".navbar .nav-links");
  if (nav && !loginForm && window.location.pathname !== "/") {
    api("/api/me").then(readJSON).then(data => {
      if (!data.authenticated) return;
      const user = document.createElement("span");
      user.className = "nav-user"; user.textContent = `Hi, ${data.user.full_name}`;
      const logout = document.createElement("button");
      logout.className = "nav-btn"; logout.textContent = "Logout";
      logout.addEventListener("click", async () => {
        if (!window.confirm("Are you sure you want to log out?")) return;
        try { await api("/api/logout", {method:"POST", body:"{}"}); } finally { window.location.href = "/"; }
      });
      nav.append(user, logout);
    }).catch(() => {});
  }
}

let loadedQuestions = [];
let currentIndex = 0;
let studentResponses = [];
let currentEvaluation = null;

async function loadQuestions() {
  const topic = selectedTopic();
  const topicNode = document.getElementById("topic-name");
  if (topicNode) topicNode.textContent = topic;
  try {
    const questions = await readJSON(await api(`/api/questions?topic=${encodeURIComponent(topic)}`));
    const mcqs = questions.filter(q => q.question_type === "MCQ").slice(0, 5);
    const descriptive = questions.filter(q => q.question_type === "Descriptive").slice(0, 5);
    if (mcqs.length < 5 || descriptive.length < 5) {
      throw new Error(`The ${topic} topic needs at least 5 MCQs and 5 descriptive questions.`);
    }
    loadedQuestions = [...mcqs, ...descriptive];
    currentIndex = 0;
    studentResponses = [];
    displayQuestion();
  } catch (error) {
    const feedback = document.getElementById("feedback");
    if (feedback) feedback.textContent = error.message;
  }
}

function displayQuestion() {
  const question = loadedQuestions[currentIndex];
  if (!question) return;
  currentEvaluation = null;
  document.getElementById("question-number").textContent = `Question ${currentIndex + 1} of ${loadedQuestions.length}`;
  document.getElementById("question-text").textContent = question.question;
  document.getElementById("progress-fill").style.width = `${((currentIndex + 1) / loadedQuestions.length) * 100}%`;
  const typeNode = document.getElementById("question-type");
  if (typeNode) typeNode.textContent = question.question_type === "MCQ" ? "Multiple-choice question" : "Short-answer question";
  const options = document.getElementById("answer-options");
  const descriptive = document.getElementById("descriptive-answer");
  const code = document.getElementById("code-question");
  const optionLabel = document.getElementById("option-label");
  options.innerHTML = "";
  descriptive.value = "";
  code.style.display = "none";
  code.textContent = "";
  document.getElementById("feedback").textContent = "";
  if (question.question_type === "MCQ") {
    optionLabel.textContent = "Choose your answer:";
    options.style.display = "grid";
    descriptive.style.display = "none";
    ["a","b","c","d"].forEach((key, index) => {
      const letter = String.fromCharCode(65 + index);
      const label = document.createElement("label");
      const input = document.createElement("input");
      input.type = "radio"; input.name = "answer"; input.value = letter;
      label.append(input, document.createTextNode(` ${letter}. ${question[`option_${key}`] || ""}`));
      options.appendChild(label);
    });
  } else {
    optionLabel.textContent = "Write your answer:";
    options.style.display = "none";
    descriptive.style.display = "block";
  }
  document.getElementById("submit-btn").style.display = "inline-block";
  document.getElementById("next-question-btn").style.display = "none";
  document.getElementById("analysis-btn").style.display = "none";
}

async function submitAnswer() {
  const question = loadedQuestions[currentIndex];
  if (!question) return;
  let answer = "";
  if (question.question_type === "MCQ") {
    const selected = document.querySelector('input[name="answer"]:checked');
    if (!selected) { alert("Please select an answer."); return; }
    answer = selected.value;
  } else {
    answer = document.getElementById("descriptive-answer").value.trim();
    if (!answer) { alert("Please write your answer."); return; }
  }
  const submit = document.getElementById("submit-btn");
  submit.disabled = true; submit.textContent = "Evaluating…";
  try {
    currentEvaluation = await readJSON(await api("/api/evaluate", {
      method:"POST", body:JSON.stringify({question_id:question.id, answer})
    }));
    studentResponses[currentIndex] = {
      question_id: question.id, question_type: question.question_type,
      answer, score: currentEvaluation.score,
      is_correct: currentEvaluation.is_correct,
      concept_tag: question.concept_tag,
      misconception_tag: question.misconception_tag,
      feedback: currentEvaluation.feedback
    };
    localStorage.setItem("studentResponses", JSON.stringify(studentResponses));
    const feedback = document.getElementById("feedback");
    const mode = currentEvaluation.evaluation_mode === "AI" ? "AI evaluation" :
      currentEvaluation.evaluation_mode === "offline" ? "Offline estimate" : "Evaluation";
    feedback.innerHTML = `<div class="feedback-card"><strong>${escapeHTML(mode)} · ${currentEvaluation.score}%</strong><p>${escapeHTML(currentEvaluation.feedback)}</p><p>${escapeHTML(currentEvaluation.improvement_tip || "")}</p></div>`;
    submit.style.display = "none";
    if (currentIndex === loadedQuestions.length - 1) {
      document.getElementById("analysis-btn").style.display = "inline-block";
    } else {
      document.getElementById("next-question-btn").style.display = "inline-block";
    }
  } catch (error) {
    document.getElementById("feedback").textContent = error.message;
  } finally {
    submit.disabled = false; submit.textContent = "Submit Answer →";
  }
}

function nextQuestion() {
  if (currentIndex < loadedQuestions.length - 1) {
    currentIndex++;
    displayQuestion();
  }
}

async function finishAssessment() {
  const button = document.getElementById("analysis-btn");
  button.disabled = true; button.textContent = "Preparing analysis…";
  try {
    const result = await readJSON(await api("/api/analyze", {
      method:"POST",
      body:JSON.stringify({
        topic:selectedTopic(),
        student_name:localStorage.getItem("studentName") || "Learner",
        responses:studentResponses
      })
    }));
    localStorage.setItem("latestAnalysis", JSON.stringify(result));
    window.location.href = "analysis.html";
  } catch (error) {
    document.getElementById("feedback").textContent = error.message;
    button.disabled = false; button.textContent = "View Learning Analysis →";
  }
}

async function loadAnalysis() {
  const raw = localStorage.getItem("latestAnalysis");
  const result = raw ? JSON.parse(raw) : null;
  if (!result) {
    document.getElementById("knowledge-score").textContent = "No result";
    document.getElementById("learning-message").textContent = "Complete an assessment to view your analysis.";
    return;
  }
  document.getElementById("knowledge-score").textContent = `${result.score}%`;
  document.getElementById("score-detail").textContent = `MCQ score: ${result.mcq_score}% · ${result.details.length} questions assessed`;
  document.getElementById("learning-status").textContent = result.status;
  document.getElementById("learning-message").textContent = result.message;
  const conceptContainer = document.getElementById("concept-results");
  conceptContainer.innerHTML = result.concept_results.map(item => `
    <div class="concept-card"><div class="concept-heading"><span>${escapeHTML(item.concept)}</span><span>${item.percentage}%</span></div>
    <div class="progress"><div class="progress-fill" style="width:${item.percentage}%"></div></div></div>`).join("");
  const gaps = document.getElementById("misconception-results");
  const weakItems = result.concept_results.filter(x => x.percentage < 70 || x.misconceptions.length);
  gaps.innerHTML = weakItems.length ? weakItems.map(item => `
    <div class="alert-card"><h3>${escapeHTML(item.concept)} · ${item.percentage}%</h3>
    <p>${item.misconceptions.length ? item.misconceptions.map(escapeHTML).join(" · ") : "This concept needs more practice."}</p></div>`).join("") :
    `<div class="feedback-card"><strong>No major learning gaps detected.</strong><p>Keep practising to maintain your understanding.</p></div>`;
  const rec = result.recommendation || {};
  document.getElementById("recommendation-results").innerHTML =
    `<p>${escapeHTML(rec.summary || "")}</p>` +
    (rec.steps || []).map((step,i) => `<div class="concept-card"><h3>${i+1}. ${escapeHTML(step.heading)}</h3><p>${escapeHTML(step.detail)}</p></div>`).join("") +
    `<p>${escapeHTML(rec.encouragement || "")}</p>`;
}
function goToRecommendedPractice() {
  const result = JSON.parse(localStorage.getItem("latestAnalysis") || "{}");
  const topic = (result.topic && result.weak_concepts && result.weak_concepts.length) ? result.topic : "Loops";
  startAssessment(topic);
}

async function loadProgress() {
  try {
    const data = await readJSON(await api("/api/progress"));
    document.getElementById("overall-progress").textContent = `${data.overall_progress}%`;
    document.getElementById("attempt-count").textContent = data.attempts.length;
    const concepts = document.getElementById("progress-concepts");
    concepts.innerHTML = data.concepts.length ? data.concepts.map(item => `
      <div class="concept-card"><div class="concept-heading"><span>${escapeHTML(item.topic)} · ${escapeHTML(item.concept_tag || "General")}</span><span>${Math.round(item.average_score)}%</span></div>
      <div class="progress"><div class="progress-fill" style="width:${Math.max(0,Math.min(100,item.average_score))}%"></div></div>
      <small>${item.practice_count} response(s)</small></div>`).join("") : "<p>Complete an assessment to start tracking progress.</p>";
    document.getElementById("attempt-history").innerHTML = data.attempts.length ? data.attempts.slice(0,10).map(a =>
      `<div class="history-row"><span>${escapeHTML(a.topic)} · ${escapeHTML(a.created_at)}</span><strong>${a.score}%</strong></div>`).join("") : "<p>No assessments completed yet.</p>";
  } catch (error) {
    document.getElementById("progress-concepts").textContent = error.message;
  }
}

async function loadLearningPath() {
  const topic = selectedTopic();
  try {
    const data = await readJSON(await api(`/api/learning-path?topic=${encodeURIComponent(topic)}`));
    document.getElementById("path-title").textContent = data.title || "Recommended for You";
    document.getElementById("path-summary").textContent = data.summary || "";
    document.getElementById("path-steps").innerHTML = (data.steps || []).map((step,i) =>
      `<div class="concept-card"><h3>${i+1}. ${escapeHTML(step.heading)}</h3><p>${escapeHTML(step.detail)}</p></div>`).join("");
    document.getElementById("path-encouragement").textContent = data.encouragement || "";
    document.getElementById("path-start-btn").onclick = () => startAssessment(topic);
  } catch (error) {
    document.getElementById("path-summary").textContent = error.message;
  }
}

function addTutorWidget() {
  if (document.getElementById("adaptiq-chat-toggle")) return;
  const toggle = document.createElement("button");
  toggle.id = "adaptiq-chat-toggle"; toggle.className = "chat-toggle"; toggle.textContent = "✦ AI Tutor";
  const panel = document.createElement("section");
  panel.id = "adaptiq-chat-panel"; panel.className = "chat-panel"; panel.style.display = "none";
  panel.innerHTML = `<div class="chat-header"><strong>AdaptIQ AI Tutor</strong><button id="chat-close" aria-label="Close chat">×</button></div>
    <div class="chat-tools"><label for="chat-mode">Learning assistant</label><select id="chat-mode">
      <option value="chat">Ask anything</option><option value="explain">Explain a topic</option>
      <option value="code">Programming help</option><option value="quiz">Generate a quiz</option>
      <option value="study_plan">Create a study plan</option></select></div>
    <div id="chat-messages" class="chat-messages"><div class="chat-bubble assistant">Hi! I'm your AdaptIQ tutor. Ask me about any course, request a simple explanation, get programming help, generate a quiz, or create a study plan.</div></div>
    <form id="chat-form" class="chat-form"><input id="chat-input" maxlength="2000" placeholder="Ask your learning question…" autocomplete="off" required><button type="submit">Send</button></form>`;
  document.body.append(toggle, panel);
  toggle.onclick = () => { panel.style.display = panel.style.display === "none" ? "flex" : "none"; };
  panel.querySelector("#chat-close").onclick = () => panel.style.display = "none";
  panel.querySelector("#chat-form").onsubmit = async event => {
    event.preventDefault();
    const input = panel.querySelector("#chat-input");
    const message = input.value.trim(); if (!message) return;
    const messages = panel.querySelector("#chat-messages");
    messages.insertAdjacentHTML("beforeend", `<div class="chat-bubble user">${escapeHTML(message)}</div>`);
    input.value = "";
    const pending = document.createElement("div"); pending.className = "chat-bubble assistant"; pending.textContent = "Thinking…"; messages.appendChild(pending);
    messages.scrollTop = messages.scrollHeight;
    try {
      const mode = panel.querySelector("#chat-mode").value;
      const data = await readJSON(await api("/api/chat", {method:"POST",body:JSON.stringify({message,mode,context:{topic:selectedTopic()}})}));
      pending.textContent = data.reply;
      pending.dataset.mode = data.mode;
    } catch (error) { pending.textContent = error.message; }
    messages.scrollTop = messages.scrollHeight;
  };
}

document.addEventListener("DOMContentLoaded", () => {
  setupAuthenticationUI();
  if (!document.getElementById("login-form")) addTutorWidget();
  if (document.getElementById("question-text")) loadQuestions();
  if (document.getElementById("knowledge-score")) loadAnalysis();
  if (document.getElementById("overall-progress")) loadProgress();
  if (document.getElementById("path-title")) loadLearningPath();
  if (document.getElementById("topics-container")) {
    const container = document.getElementById("topics-container");
    api("/api/courses").then(readJSON).then(courses => {
      const icons = {
        "Python Programming":"🐍", "Java Programming":"☕", "C Programming":"💻",
        "C++ Programming":"⚙️", "JavaScript":"🟨", "Web Development":"🌐",
        "SQL and DBMS":"🗄️", "Data Structures":"🌳",
        "AI and Machine Learning":"🤖", "Operating Systems":"🖥️"
      };
      container.innerHTML = courses.map(course => `
        <section class="course-card">
          <div class="course-heading"><span class="course-icon">${icons[course.course_name] || "📘"}</span>
            <div><h3>${escapeHTML(course.course_name)}</h3><p>${escapeHTML(course.description)}</p></div>
          </div>
          <div class="course-topics">${course.topics.map(topic => `
            <article class="course-topic">
              <div><h4>${escapeHTML(topic.topic_name)}</h4><small>${topic.question_count} practice questions</small></div>
              <button type="button" class="topic-start-btn" data-topic="${escapeHTML(topic.topic_name)}">Start Learning</button>
            </article>`).join("")}</div>
        </section>`).join("");
      container.querySelectorAll(".topic-start-btn").forEach(button => {
        button.addEventListener("click", () => startAssessment(button.dataset.topic));
      });
      const courseCount = document.getElementById("available-course-count");
      if (courseCount) courseCount.textContent = courses.length;
    }).catch(error => { container.textContent = error.message; });
  }
  if (document.getElementById("available-question-count")) {
    api("/api/health").then(readJSON).then(data => {
      const label = document.getElementById("ai-mode-label");
      if (label) label.textContent = data.ai_enabled ? "AI Active" : "AI Ready";
    }).catch(() => {});
    api("/api/topics").then(readJSON).then(topics => {
      const count = topics.reduce((sum,t) => sum + t.question_count, 0);
      const node = document.getElementById("available-question-count");
      if (node) node.textContent = count;
    }).catch(() => {});
  }
});
