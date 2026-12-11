CREATE TABLE User (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);

CREATE TABLE Message (
    text TEXT NOT NULL,
    user_id INTEGER NOT NULL REFERENCES "User" (id)
);
