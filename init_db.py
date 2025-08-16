import sqlite3
import bcrypt

def init_db():
    con = sqlite3.connect('database.db')
    cur = con.cursor()

    # Users Table
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password BLOB,
        is_admin INTEGER DEFAULT 0
    )''')

    # Predictions Table
    cur.execute('''CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        disease TEXT,
        input_data TEXT,
        prediction_result TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )''')

    # Default admin
    cur.execute("SELECT * FROM users WHERE username = ?", ('admin',))
    if not cur.fetchone():
        hashed = bcrypt.hashpw('admin123'.encode(), bcrypt.gensalt())
        cur.execute("INSERT INTO users (username, password, is_admin) VALUES (?, ?, ?)",
                    ('admin', hashed, 1))

    con.commit()
    con.close()
    print("Database initialized with default admin.")

if __name__ == '__main__':
    init_db()
