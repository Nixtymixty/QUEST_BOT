import sqlite3


class Database:
	def __init__(self):
		self.conn = sqlite3.connect("data/quests.db")
		self.cur = self.conn.cursor()
		self.create_tables()

	def create_tables(self):
		self.cur.execute("""
CREATE TABLE IF NOT EXISTS users (
user_id INTEGER PRIMARY KEY,
difficulty INTEGER DEFAULT 1,
pending_quests INTEGER DEFAULT 0
)
""")
		self.conn.commit()

	def get_user(self, user_id):
		self.cur.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
		return self.cur.fetchone()

	def add_user(self, user_id):
		self.cur.execute("INSERT OR IGNORE INTO users (user_id) VALUES (?)", (user_id,))
		self.conn.commit()

	def update_user(self, user_id, difficulty=None, pending=None):
		if difficulty is not None:
			self.cur.execute("UPDATE users SET difficulty = ? WHERE user_id = ?", (difficulty, user_id))
		if pending is not None:
			self.cur.execute("UPDATE users SET pending_quests = ? WHERE user_id = ?", (pending, user_id))
		self.conn.commit()