# Text-to-SQL Chatbot

A minimal terminal chatbot that converts natural language to SQL using the Gemini API and runs queries against a local SQLite database.

## Project Structure

```
text_to_sql/
├── main.py          # Chat loop (entry point)
├── llm.py           # Gemini API: natural language → SQL
├── db.py            # SQLite connection and query execution
├── ingest.py        # CSV → SQLite loader
├── users.csv        # Sample dataset
├── requirements.txt
└── venv/            # Virtual environment (not committed)
```

## Setup

### 1. Activate the virtual environment

```bash
source venv/bin/activate
```

### 2. Set your OpenAI API key

```bash
export OPENAI_API_KEY=your_key_here
```

Or create a `.env` file:

```
OPENAI_API_KEY=your_key_here
```

### 3. Load the CSV into SQLite

```bash
python ingest.py
```

This creates `data.db` with a `users` table populated from `users.csv`.

### 4. Start the chatbot

```bash
python main.py
```

Type `exit` to quit.

## Example

```
You: show all users from Bangalore
SQL: SELECT * FROM users WHERE city = 'Bangalore'
('1', 'Alice', '25', 'Bangalore', 'Engineering', '85000')
('3', 'Carol', '28', 'Bangalore', 'Engineering', '90000')

You: who earns more than 100000
SQL: SELECT * FROM users WHERE CAST(salary AS INTEGER) > 100000
('4', 'David', '45', 'Delhi', 'Management', '120000')
('8', 'Henry', '50', 'Delhi', 'Management', '135000')

You: exit
```

## Dataset

`users.csv` columns: `id, name, age, city, department, salary`

To use a different CSV, replace `users.csv`, re-run `ingest.py`, and update the `SCHEMA` string in `llm.py`.

## Dependencies

- `openai` — OpenAI API client
- `python-dotenv` — optional `.env` file support
- `sqlite3`, `csv`, `os` — Python standard library
