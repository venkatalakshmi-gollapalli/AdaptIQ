"""Seed the multi-course catalogue and starter question banks for AdaptIQ."""
from database import get_db_connection, create_tables

COURSES = {
    "Python Programming": ["Variables", "Data Types", "Operators", "Conditionals", "Loops", "Functions", "Lists", "Strings", "Tuples", "Dictionaries", "Sets", "File Handling", "Exception Handling", "Object-Oriented Programming", "Modules and Packages", "List Comprehensions"],
    "Java Programming": ["Java Basics", "Control Statements", "Classes and Objects"],
    "C Programming": ["C Fundamentals", "Arrays and Strings", "Functions and Pointers"],
    "C++ Programming": ["C++ Basics", "Object-Oriented Programming in C++", "STL and File Handling"],
    "JavaScript": ["JavaScript Fundamentals", "DOM Manipulation", "Events and Async JavaScript"],
    "Web Development": ["HTML Fundamentals", "CSS Styling", "Responsive Web Design"],
    "SQL and DBMS": ["Database Fundamentals", "SQL Queries", "Normalization and Transactions"],
    "Data Structures": ["Arrays and Linked Lists", "Stacks and Queues", "Trees and Graphs"],
    "AI and Machine Learning": ["AI Fundamentals", "Machine Learning Basics", "Neural Networks"],
    "Operating Systems": ["OS Fundamentals", "Process and Memory Management", "File Systems and Scheduling"],
}

# Each topic receives a small, usable practice set. These questions are deliberately
# introductory so learners can begin an assessment immediately after choosing a topic.
def make_questions(course, topic):
    mcqs = [
        (f"What is the main purpose of studying {topic} in {course}?", "To understand and apply an important programming or computing concept", "To replace the operating system", "To design computer hardware only", "To avoid writing programs", "A", f"Purpose of {topic}", f"Confusing the topic with unrelated computer tasks"),
        (f"Which is the best way to learn {topic}?", "Memorize without practice", "Study the concept and solve practical examples", "Skip the fundamentals", "Only read the topic name", "B", f"Learning {topic}", f"Ignoring hands-on practice in {topic}"),
        (f"When using {topic}, what should a learner do first?", "Ignore the requirements", "Choose random syntax", "Understand the problem and the relevant concept", "Delete the program", "C", f"Applying {topic}", f"Starting implementation without understanding the problem"),
        (f"Which activity helps check understanding of {topic}?", "Avoiding examples", "Changing unrelated settings", "Skipping output", "Writing and testing a small example", "D", f"Practising {topic}", f"Not testing the example"),
        (f"If an example involving {topic} gives an unexpected result, what is the best next step?", "Check the logic, inputs and error message", "Assume the computer is broken", "Remove every line", "Ignore the result", "A", f"Debugging {topic}", f"Not tracing the cause of an unexpected result"),
    ]
    descriptions = [
        (f"Explain the basic idea of {topic} and why it is useful in {course}.", f"{topic} is an important area of {course}. It helps developers understand and solve computing problems. A clear explanation should include its purpose, key terms and a simple example."),
        (f"Describe one practical situation where {topic} can be used.", f"A practical use of {topic} is when building or maintaining an application. The learner should identify the problem, apply the relevant concept, and test the result with suitable inputs."),
        (f"Write the steps you would follow to solve a beginner problem using {topic}.", f"First understand the problem and expected output. Next identify the concepts from {topic}, plan the solution, implement it, test normal and edge cases, and correct any errors."),
        (f"Mention two common mistakes beginners may make while learning {topic}, and how to avoid them.", f"Beginners may misunderstand the basic terminology or skip testing. These mistakes can be reduced by reviewing fundamentals, practising small examples, reading errors carefully and checking results."),
        (f"How is practical practice helpful when learning {topic}? Give an example.", f"Practice connects theory with real use. For example, a learner can create a small exercise related to {topic}, run it with different inputs, observe the output and improve the solution."),
    ]
    return mcqs, descriptions


def seed():
    create_tables()
    with get_db_connection() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS courses (
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL UNIQUE,
            description TEXT NOT NULL DEFAULT ''
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS course_topics (
            topic_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            topic_name TEXT NOT NULL,
            UNIQUE(course_id, topic_name),
            FOREIGN KEY(course_id) REFERENCES courses(course_id) ON DELETE CASCADE
        )""")
        for course, topics in COURSES.items():
            db.execute("INSERT OR IGNORE INTO courses(course_name, description) VALUES(?,?)",
                       (course, f"Learn {course} through guided topics and practice assessments."))
            course_id = db.execute("SELECT course_id FROM courses WHERE course_name=?", (course,)).fetchone()[0]
            for topic in topics:
                db.execute("INSERT OR IGNORE INTO course_topics(course_id, topic_name) VALUES(?,?)", (course_id, topic))
                # Preserve the existing richer Python question bank. Seed starter questions
                # only for topics that do not already have a complete question set.
                counts = db.execute("SELECT COUNT(*) AS n FROM questions WHERE topic=?", (topic,)).fetchone()["n"]
                if counts >= 10:
                    continue
                mcqs, descriptive = make_questions(course, topic)
                for q, a, b, c, d, correct, concept, misconception in mcqs:
                    db.execute("""INSERT INTO questions
                        (topic, question, option_a, option_b, option_c, option_d, correct_answer,
                         difficulty, question_type, sample_answer, concept_tag, misconception_tag)
                         VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
                        (topic, q, a, b, c, d, correct, "Beginner", "MCQ", f"Correct answer: {correct}. {a if correct == 'A' else b if correct == 'B' else c if correct == 'C' else d}", concept, misconception))
                for q, answer in descriptive:
                    db.execute("""INSERT INTO questions
                        (topic, question, option_a, option_b, option_c, option_d, correct_answer,
                         difficulty, question_type, sample_answer, concept_tag, misconception_tag)
                        VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
                        (topic, q, "Written response", "Written response", "Written response", "Written response", "N/A",
                         "Beginner", "Descriptive", answer, f"{topic} application", f"Incomplete explanation of {topic}"))
    print("Course catalogue and topic question banks are ready.")

if __name__ == "__main__":
    seed()
