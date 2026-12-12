import psycopg

# Connect to your running Docker Postgres container
conn_str = "postgresql://postgres:secretpass@localhost:5432/postgres"

with psycopg.connect(conn_str) as conn:
    with conn.cursor() as cur:
        # Insert a new log entry from Python
        cur.execute(
            "INSERT INTO llm_logs (user_id, model, input_tokens, output_tokens) VALUES (%s, %s, %s, %s);",
            (1, "gemini-2.5-flash", 500, 150)
        )
        # Query total tokens per user
        cur.execute("""
            SELECT u.email, SUM(l.input_tokens + l.output_tokens) AS total_tokens
            FROM users u
            JOIN llm_logs l ON u.user_id = l.user_id
            GROUP BY u.email;
        """)
        for row in cur.fetchall():
            print(row)