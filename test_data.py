# test_data.py - helper random generators
import time

def random_email():
    return f"user_{int(time.time()*1000)}@example.com"

def random_password():
    return f"Pwd{int(time.time()*1000)}!"

def random_name():
    return f"user_{int(time.time()*1000)}"
