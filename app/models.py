from app.database import db
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class Task:
    VALID_STATUSES = ['todo', 'in_progress', 'done']
    VALID_SORT_FIELDS = ['created_at', 'due_date']
    
    @staticmethod
    def validate_status(status):
        """Validate task status"""
        return status in Task.VALID_STATUSES
    
    @staticmethod
    def create(title, description=None, status='todo', due_date=None):
        """Create a new task"""
        if not title or not title.strip():
            raise ValueError("Title is required")
        
        if not Task.validate_status(status):
            raise ValueError(f"Invalid status. Must be one of: {', '.join(Task.VALID_STATUSES)}")
        
        query = """
        INSERT INTO tasks (title, description, status, due_date)
        VALUES (?, ?, ?, ?)
        """
        
        try:
            db.execute_query(query, (title.strip(), description, status, due_date))
            
            # Get the last inserted task
            last_task = db.execute_one("SELECT * FROM tasks WHERE id = last_insert_rowid()")
            logger.info(f"Task created with ID: {last_task['id']}")
            return Task._format_task(last_task)
        except Exception as e:
            logger.error(f"Error creating task: {e}")
            raise
    
    @staticmethod
    def get_all(status_filter=None, search_query=None, sort_by='created_at'):
        """Get all tasks with optional filters"""
        query = "SELECT * FROM tasks WHERE 1=1"
        params = []
        
        if status_filter:
            query += " AND status = ?"
            params.append(status_filter)
        
        if search_query:
            query += " AND (title LIKE ? OR description LIKE ?)"
            search_pattern = f"%{search_query}%"
            params.extend([search_pattern, search_pattern])
        
        if sort_by in Task.VALID_SORT_FIELDS:
            # SQLite doesn't support NULLS LAST, so we use CASE
            if sort_by == 'due_date':
                query += f" ORDER BY CASE WHEN {sort_by} IS NULL THEN 1 ELSE 0 END, {sort_by} DESC, created_at DESC"
            else:
                query += f" ORDER BY {sort_by} DESC"
        else:
            query += " ORDER BY created_at DESC"
        
        try:
            results = db.execute_query(query, params, fetch=True)
            return [Task._format_task(task) for task in results]
        except Exception as e:
            logger.error(f"Error fetching tasks: {e}")
            raise
    
    @staticmethod
    def get_by_id(task_id):
        """Get a single task by ID"""
        query = "SELECT * FROM tasks WHERE id = ?"
        
        try:
            result = db.execute_one(query, (task_id,))
            if result:
                return Task._format_task(result)
            return None
        except Exception as e:
            logger.error(f"Error fetching task {task_id}: {e}")
            raise
    
    @staticmethod
    def update(task_id, title=None, description=None, status=None, due_date=None):
        """Update a task"""
        # First check if task exists
        existing_task = Task.get_by_id(task_id)
        if not existing_task:
            return None
        
        # Validate status if provided
        if status is not None and not Task.validate_status(status):
            raise ValueError(f"Invalid status. Must be one of: {', '.join(Task.VALID_STATUSES)}")
        
        # Build update query dynamically
        update_fields = []
        params = []
        
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty")
            update_fields.append("title = ?")
            params.append(title.strip())
        
        if description is not None:
            update_fields.append("description = ?")
            params.append(description)
        
        if status is not None:
            update_fields.append("status = ?")
            params.append(status)
        
        if due_date is not None:
            update_fields.append("due_date = ?")
            params.append(due_date)
        
        if not update_fields:
            return existing_task
        
        params.append(task_id)
        query = f"""
        UPDATE tasks
        SET {', '.join(update_fields)}
        WHERE id = ?
        """
        
        try:
            db.execute_query(query, params)
            # Fetch updated task
            result = Task.get_by_id(task_id)
            logger.info(f"Task {task_id} updated successfully")
            return result
        except Exception as e:
            logger.error(f"Error updating task {task_id}: {e}")
            raise
    
    @staticmethod
    def delete(task_id):
        """Delete a task"""
        query = "DELETE FROM tasks WHERE id = ?"
        
        try:
            rowcount = db.execute_query(query, (task_id,))
            if rowcount > 0:
                logger.info(f"Task {task_id} deleted successfully")
                return True
            return False
        except Exception as e:
            logger.error(f"Error deleting task {task_id}: {e}")
            raise
    
    @staticmethod
    def _format_task(task_dict):
        """Format task dictionary for JSON response"""
        return {
            'id': task_dict['id'],
            'title': task_dict['title'],
            'description': task_dict['description'],
            'status': task_dict['status'],
            'created_at': task_dict['created_at'],
            'due_date': task_dict['due_date']
        }
