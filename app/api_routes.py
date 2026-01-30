from flask import Blueprint, request, jsonify
from app.models import Task
import logging

logger = logging.getLogger(__name__)

api = Blueprint('api', __name__, url_prefix='/api')

@api.route('/tasks', methods=['POST'])
def create_task():
    """Create a new task"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body must be JSON'}), 400
        
        title = data.get('title')
        description = data.get('description')
        status = data.get('status', 'todo')
        due_date = data.get('due_date')
        
        task = Task.create(title, description, status, due_date)
        return jsonify(task), 201
        
    except ValueError as e:
        logger.warning(f"Validation error: {e}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logger.error(f"Error creating task: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api.route('/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks with optional filters"""
    try:
        status_filter = request.args.get('status')
        search_query = request.args.get('q')
        sort_by = request.args.get('sort', 'created_at')
        
        # Validate status filter
        if status_filter and status_filter not in Task.VALID_STATUSES:
            return jsonify({'error': f'Invalid status. Must be one of: {", ".join(Task.VALID_STATUSES)}'}), 400
        
        tasks = Task.get_all(status_filter, search_query, sort_by)
        return jsonify(tasks), 200
        
    except Exception as e:
        logger.error(f"Error fetching tasks: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a single task by ID"""
    try:
        task = Task.get_by_id(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        return jsonify(task), 200
        
    except Exception as e:
        logger.error(f"Error fetching task {task_id}: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update a task"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body must be JSON'}), 400
        
        title = data.get('title')
        description = data.get('description')
        status = data.get('status')
        due_date = data.get('due_date')
        
        task = Task.update(task_id, title, description, status, due_date)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        return jsonify(task), 200
        
    except ValueError as e:
        logger.warning(f"Validation error: {e}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logger.error(f"Error updating task {task_id}: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@api.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    try:
        success = Task.delete(task_id)
        
        if not success:
            return jsonify({'error': 'Task not found'}), 404
        
        return jsonify({'message': 'Task deleted successfully'}), 200
        
    except Exception as e:
        logger.error(f"Error deleting task {task_id}: {e}")
        return jsonify({'error': 'Internal server error'}), 500
