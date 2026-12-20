import subprocess

def run(cmd):
    return subprocess.call(cmd, shell=True)

def query(cur, uid):
    cur.execute("SELECT * FROM users WHERE id = " + uid)
