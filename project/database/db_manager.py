import sqlite3
import os
from datetime import datetime
from project.utils.logger import logger

class DatabaseManager:
    """Gerencia o histórico de conversões via SQLite."""
    
    def __init__(self, db_path: str = "history.db"):
        self.db_path = db_path
        self._initialize_db()

    def _initialize_db(self):
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS conversion_history (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        filename TEXT NOT NULL,
                        conversion_date TEXT NOT NULL,
                        voice TEXT NOT NULL,
                        language TEXT NOT NULL,
                        duration_seconds REAL
                    )
                ''')
                conn.commit()
        except sqlite3.Error as e:
            logger.error(f"Erro ao inicializar banco de dados: {e}")

    def add_history(self, filename: str, voice: str, language: str, duration: float):
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                cursor.execute(
                    "INSERT INTO conversion_history (filename, conversion_date, voice, language, duration_seconds) VALUES (?, ?, ?, ?, ?)",
                    (filename, date_str, voice, language, duration)
                )
                conn.commit()
                logger.info(f"Histórico salvo para {filename}")
        except sqlite3.Error as e:
            logger.error(f"Erro ao salvar histórico: {e}")