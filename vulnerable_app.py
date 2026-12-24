import hashlib
import sqlite3

ADMIN_PASSWORD = "admin123"

db = sqlite3.connect(":memory:")
hashed = hashlib.md5(ADMIN_PASSWORD.encode()).hexdigest()
db.execute("CREATE TABLE users (name TEXT, password TEXT)")
db.execute("INSERT INTO users VALUES ('admin', ?)", (hashed,))

name = input("Username: ")
password = input("Password: ")
hashed = hashlib.md5(password.encode()).hexdigest()

query = f"SELECT * FROM users WHERE name = '{name}' AND password = '{hashed}'"

if db.execute(query).fetchone():
    print("Login successful")
    print(eval(input("Enter a sum to calculate: ")))
else:
    print("Login failed")