CREATE TABLE IF NOT EXISTS chunks (
    id INTEGER PRIMARY KEY,
    source TEXT NOT NULL UNIQUE,
    content TEXT NOT NULL,
    embedding TEXT NOT NULL,
    model TEXT NOT NULL
);
