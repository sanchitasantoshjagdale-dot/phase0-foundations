CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    tier VARCHAR(50) DEFAULT 'free'
);

CREATE TABLE llm_logs (
    log_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    model VARCHAR(100) NOT NULL,
    input_tokens INT NOT NULL,
    output_tokens INT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_llm_logs_user_id ON llm_logs(user_id);

INSERT INTO users (email, tier) VALUES 
    ('arjun@college.edu', 'pro'),
    ('neha@college.edu', 'free');

INSERT INTO llm_logs (user_id, model, input_tokens, output_tokens) VALUES
    (1, 'gemini-2.5-flash', 450, 120),
    (1, 'gemini-2.5-pro', 1200, 800),
    (2, 'gemini-2.5-flash', 300, 90);

SELECT 
    u.email,
    u.tier,
    COUNT(l.log_id) AS total_calls,
    SUM(l.input_tokens + l.output_tokens) AS total_tokens
FROM users u
LEFT JOIN llm_logs l ON u.user_id = l.user_id
GROUP BY u.user_id, u.email, u.tier
ORDER BY total_tokens DESC;