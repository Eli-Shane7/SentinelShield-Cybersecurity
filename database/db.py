import sqlite3
import os


class DatabaseManager:

    def __init__(self):

        os.makedirs("database", exist_ok=True)

        self.connection = sqlite3.connect(
            "database/sentinelshield.db",
            check_same_thread=False
        )

        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS attacks (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            source_ip TEXT,

            attack_type TEXT,

            severity TEXT
        )
        """)

        self.connection.commit()

    def log_attack(
        self,
        source_ip,
        attack_type,
        severity
    ):

        self.cursor.execute("""
        INSERT INTO attacks
        (timestamp, source_ip, attack_type, severity)

        VALUES (?, ?, ?, ?)
        """, (
            str(__import__("datetime").datetime.now()),
            source_ip,
            attack_type,
            severity
        ))

        self.connection.commit()

        print(
            f"[DATABASE] Logged: "
            f"{attack_type} from {source_ip}"
        )