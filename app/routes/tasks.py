from flask import Blueprint, render_template, url_for, request, redirect, flash, session
from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/')
def view_tasks():
    # Redirect to login if user is not in session
    if 'user' not in session:
        # If the user is on the root path without logging in, redirect them to login
        return redirect(url_for('auth.login'))
    
    tasks = Task.query.all()
    # Ensure the user sees the attractive tasks.html with the tasks data
    return render_template('tasks.html', tasks=tasks)

@tasks_bp.route('/add', methods=["POST"])
def add_task():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    title = request.form.get('title')
    if title:
        new_task = Task(title=title, status='Pending')
        db.session.add(new_task)
        db.session.commit()
        flash('Task added successfully', 'success')

    # Corrected function name from add_task to add_tasks in HTML, keeping function name as add_task for consistency here
    return redirect(url_for('tasks.view_tasks')) 

@tasks_bp.route('/toggle/<int:task_id>', methods=["POST"])
def toggle_status(task_id):
    if 'user' not in session:
        return redirect(url_for('auth.login'))
        
    task = Task.query.get(task_id)
    if task:
        if task.status == 'Pending':
            task.status = 'Working'
        elif task.status == 'Working':
            task.status = 'Done'
        else:
            task.status = 'Pending'
        db.session.commit()
    return redirect(url_for('tasks.view_tasks'))

# NEW ROUTE: Added delete_task route to match the task.html template
@tasks_bp.route('/delete/<int:task_id>', methods=["POST"])
def delete_task(task_id):
    if 'user' not in session:
        return redirect(url_for('auth.login'))
        
    task = Task.query.get(task_id)
    if task:
        db.session.delete(task)
        db.session.commit()
        flash('Task deleted!', 'danger')
    return redirect(url_for('tasks.view_tasks'))

@tasks_bp.route('/clear', methods=["POST"])
def clear_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
        
    # Using Task.query.delete() requires synchronization, simpler to use session.query
    Task.query.delete()
    db.session.commit()
    flash('All tasks cleared!', 'info')
    return redirect(url_for('tasks.view_tasks'))
