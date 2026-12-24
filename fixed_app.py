import hashlib
import hmac
import os
import sqlite3
from getpass import getpass

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600000)

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, salt BLOB, password BLOB)")

salt = os.urandom(16)
new_password = getpass("Create an admin password: ")
db.execute("INSERT INTO users VALUES (?, ?, ?)",
           ("admin", salt, hash_password(new_password, salt)))

name = input("Username: ")
password = getpass("Password: ")
user = db.execute("SELECT salt, password FROM users WHERE name = ?", (name,)).fetchone()

if user and hmac.compare_digest(user[1], hash_password(password, user[0])):
    print("Login successful")
    try:
        first = float(input("First number: "))
        second = float(input("Second number: "))
        print("Sum:", first + second)
    except ValueError:
        print("Numbers only")
else:
    print("Login failed")