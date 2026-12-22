from database import create_tables
from seed_data import add_questions
from extended_topics import add_extended_questions
from seed_courses import seed as seed_courses

if __name__ == "__main__":
    create_tables()
    # Both seeders are idempotent: existing questions are preserved, new ones are added.
    add_questions()
    add_extended_questions()
    seed_courses()
    print("AdaptIQ database is ready.")
