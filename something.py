import sqlite3

class VulnerableUserDatabase:
    def __init__(self):
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                password TEXT,
                email TEXT
            )
        ''')
        self.cursor.execute("INSERT INTO users VALUES (1, 'admin', 'admin123', 'admin@example.com')")
        self.cursor.execute("INSERT INTO users VALUES (2, 'user1', 'pass123', 'user1@example.com')")
        self.conn.commit()
    
    def login_vulnerable(self, username, password):
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        print(f"[VULNERABLE] Executing query: {query}")
        self.cursor.execute(query)
        return self.cursor.fetchone()
    
    def search_user_vulnerable(self, search_term):
        query = "SELECT * FROM users WHERE username LIKE '%" + search_term + "%'"
        print(f"[VULNERABLE] Executing query: {query}")
        self.cursor.execute(query)
        return self.cursor.fetchall()


class SecureUserDatabase:
    def __init__(self):
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                password TEXT,
                email TEXT
            )
        ''')
        self.cursor.execute("INSERT INTO users VALUES (1, 'admin', 'admin123', 'admin@example.com')")
        self.conn.commit()
    
    def login_secure(self, username, password):
        """SECURE: Using parameterized queries"""
        query = "SELECT * FROM users WHERE username = ? AND password = ?"
        print(f"[SECURE] Executing parameterized query")
        self.cursor.execute(query, (username, password))
        return self.cursor.fetchone()


if __name__ == "__main__":
    print("=" * 60)
    print("SQL INJECTION DEMONSTRATION")
    print("=" * 60)
    
    vuln_db = VulnerableUserDatabase()
    
    # Normal login
    print("\n[*] Normal login attempt:")
    result = vuln_db.login_vulnerable("admin", "admin123")
    print(f"Result: {result}")

    print("\n[*] SQL Injection attack:")
    malicious_username = "' OR '1'='1' --"
    result = vuln_db.login_vulnerable(malicious_username, "anything")
    print(f"Result: {result}")
