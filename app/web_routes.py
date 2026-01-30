from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import Task
import logging

logger = logging.getLogger(__name__)

web = Blueprint('web', __name__)

@web.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@web.route('/tasks')
def tasks():
    """Tasks page with filters"""
    try:
        status_filter = request.args.get('status')
        search_query = request.args.get('q')
        
        tasks = Task.get_all(status_filter, search_query)
        
        return render_template(
            'tasks.html', 
            tasks=tasks, 
            current_status=status_filter,
            search_query=search_query or ''
        )
        
    except Exception as e:
        logger.error(f"Error loading tasks page: {e}")
        flash('Error loading tasks', 'error')
        return render_template('tasks.html', tasks=[], current_status=None, search_query='')

@web.route('/tasks/create', methods=['GET', 'POST'])
def create_task():
    """Create new task page"""
    if request.method == 'POST':
        try:
            title = request.form.get('title')
            description = request.form.get('description')
            status = request.form.get('status', 'todo')
            due_date = request.form.get('due_date')
            
            # Convert empty string to None for due_date
            if due_date == '':
                due_date = None
            
            Task.create(title, description, status, due_date)
            flash('Task created successfully!', 'success')
            return redirect(url_for('web.tasks'))
            
        except ValueError as e:
            flash(str(e), 'error')
        except Exception as e:
            logger.error(f"Error creating task: {e}")
            flash('Error creating task', 'error')
    
    return render_template('create_task.html')

@web.route('/tasks/<int:task_id>/edit', methods=['GET', 'POST'])
def edit_task(task_id):
    """Edit task page"""
    if request.method == 'POST':
        try:
            title = request.form.get('title')
            description = request.form.get('description')
            status = request.form.get('status')
            due_date = request.form.get('due_date')
            
            # Convert empty string to None for due_date
            if due_date == '':
                due_date = None
            
            task = Task.update(task_id, title, description, status, due_date)
            
            if not task:
                flash('Task not found', 'error')
                return redirect(url_for('web.tasks'))
            
            flash('Task updated successfully!', 'success')
            return redirect(url_for('web.tasks'))
            
        except ValueError as e:
            flash(str(e), 'error')
        except Exception as e:
            logger.error(f"Error updating task: {e}")
            flash('Error updating task', 'error')
    
    try:
        task = Task.get_by_id(task_id)
        if not task:
            flash('Task not found', 'error')
            return redirect(url_for('web.tasks'))
        
        return render_template('edit_task.html', task=task)
        
    except Exception as e:
        logger.error(f"Error loading task: {e}")
        flash('Error loading task', 'error')
        return redirect(url_for('web.tasks'))

@web.route('/tasks/<int:task_id>/mark-done', methods=['POST'])
def mark_task_done(task_id):
    """Mark task as done"""
    try:
        task = Task.update(task_id, status='done')
        
        if not task:
            flash('Task not found', 'error')
        else:
            flash('Task marked as done!', 'success')
            
    except Exception as e:
        logger.error(f"Error marking task as done: {e}")
        flash('Error updating task', 'error')
    
    return redirect(url_for('web.tasks'))

@web.route('/tasks/<int:task_id>/delete', methods=['POST'])
def delete_task(task_id):
    """Delete task"""
    try:
        success = Task.delete(task_id)
        
        if not success:
            flash('Task not found', 'error')
        else:
            flash('Task deleted successfully!', 'success')
            
    except Exception as e:
        logger.error(f"Error deleting task: {e}")
        flash('Error deleting task', 'error')
    
    return redirect(url_for('web.tasks'))
