import sqlite3
import os
from dotenv import load_dotenv
import logging
from contextlib import contextmanager

load_dotenv()

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self.db_path = os.getenv('DB_PATH', 'data/tasks.db')
        # Ensure data directory exists
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
    
    @contextmanager
    def get_connection(self):
        """Get database connection as context manager"""
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Return rows as dictionaries
            yield conn
        except Exception as e:
            if conn:
                conn.rollback()
            logger.error(f"Database connection error: {e}")
            raise
        finally:
            if conn:
                conn.close()
    
    def execute_query(self, query, params=None, fetch=False):
        """Execute a query and optionally fetch results"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            
            if fetch:
                rows = cursor.fetchall()
                # Convert sqlite3.Row to dict
                return [dict(row) for row in rows]
            else:
                conn.commit()
                return cursor.rowcount
    
    def execute_one(self, query, params=None):
        """Execute a query and fetch one result"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            row = cursor.fetchone()
            conn.commit()
            
            if row:
                return dict(row)
            return None
    
    def init_db(self):
        """Initialize database tables"""
        create_table_query = """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL DEFAULT 'todo',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            due_date DATE,
            CHECK (status IN ('todo', 'in_progress', 'done'))
        );
        """
        try:
            self.execute_query(create_table_query)
            logger.info("Database initialized successfully")
        except Exception as e:
            logger.error(f"Database initialization error: {e}")
            raise

db = Database()
