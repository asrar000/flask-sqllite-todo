from app import create_app
from app.database import db
import logging

logger = logging.getLogger(__name__)

app = create_app()

if __name__ == '__main__':
    # Initialize database
    try:
        db.init_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        exit(1)
    
    # Run application
    app.run(debug=True, host='0.0.0.0', port=5000)
