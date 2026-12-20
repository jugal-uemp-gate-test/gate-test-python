import sqlite3
def get_user(user_id):
    cur = sqlite3.connect("app.db").cursor()
    cur.execute("SELECT * FROM users WHERE id = " + user_id)
    return cur.fetchall()
