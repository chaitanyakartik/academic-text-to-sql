import os
import sys
import csv
import sqlite3
from google import genai
from dotenv import load_dotenv

load_dotenv("/Users/chaitanyakartik/Learning Projects/NLP Assignments/text_to_sql/.env")

DB_PATH = "data.db"
CSV_PATH = "users.csv"

SCHEMA = """
Table: users
Columns: id, name, age, city, department, salary
"""

SYSTEM_PROMPT = f"""You are a system that converts natural language into SQL queries.

{SCHEMA}Rules:
- Return ONLY the SQL query, no explanation, no markdown, no code fences.
- All column values are stored as TEXT, so cast when needed (e.g. CAST(age AS INTEGER)).
- For text comparisons, always use LIKE instead of = to ensure case-insensitive matching (e.g. WHERE name LIKE 'john' instead of WHERE name = 'john').
"""

def ingest():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id TEXT, name TEXT, age TEXT, city TEXT, department TEXT, salary TEXT
        )
    """)
    cur.execute("DELETE FROM users")
    with open(CSV_PATH, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute(
                "INSERT INTO users VALUES (?, ?, ?, ?, ?, ?)",
                (row["id"], row["name"], row["age"], row["city"], row["department"], row["salary"])
            )
    conn.commit()
    conn.close()
    print(f"Ingested {CSV_PATH} into {DB_PATH}.")

def run_query(sql: str) -> list:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(sql)
    results = cur.fetchall()
    conn.close()
    return results

def to_sql(user_query: str) -> str:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    prompt = f"{SYSTEM_PROMPT}\nUser: {user_query}\nSQL:"
    response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
    text = response.text or response.candidates[0].content.parts[-1].text
    return text.strip()

def chat():
    print("Text-to-SQL Chatbot (type 'exit' to quit)\n")
    while True:
        user_input = input("You: ").strip()
        if not user_input or user_input.lower() == "exit":
            break

        sql = to_sql(user_input)
        print(f"SQL: {sql}")

        try:
            results = run_query(sql)
            if results:
                for row in results:
                    print(row)
            else:
                print("(no results)")
        except Exception as e:
            print(f"Error: {e}")

        print()

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("ingest", "chat"):
        print("Usage: python main.py [ingest|chat]")
        sys.exit(1)

    if sys.argv[1] == "ingest":
        ingest()
    elif sys.argv[1] == "chat":
        chat()

