import sqlite3
import json
from app.models.user import User
from app.models.chat_log import ChatLog

class Database:
    def __init__(self, db_path='whatsapp_bot.db'):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                phone_number TEXT PRIMARY KEY,
                data TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                phone_number TEXT,
                message TEXT,
                direction TEXT,
                timestamp TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def save_user(self, user):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('INSERT OR REPLACE INTO users (phone_number, data) VALUES (?, ?)',
                       (user.phone_number, json.dumps(user.to_dict())))
        conn.commit()
        conn.close()

    def get_user(self, phone_number):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT data FROM users WHERE phone_number = ?', (phone_number,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User.from_dict(json.loads(row[0]))
        return None

    def save_chat_log(self, chat_log):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO chat_logs (phone_number, message, direction, timestamp) VALUES (?, ?, ?, ?)',
                       (chat_log.phone_number, chat_log.message, chat_log.direction, chat_log.timestamp.isoformat()))
        conn.commit()
        conn.close()

    def get_chat_logs(self, phone_number, limit=10):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT message, direction, timestamp FROM chat_logs WHERE phone_number = ? ORDER BY timestamp DESC LIMIT ?',
                       (phone_number, limit))
        rows = cursor.fetchall()
        conn.close()
        return [ChatLog(phone_number, row[0], row[1], row[2]) for row in rows]
