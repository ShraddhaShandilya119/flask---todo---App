from flask import Blueprint, render_template, url_for, request, redirect, flash, session

auth_bp = Blueprint('auth', __name__)

# Dummy users for basic login simulation
USERS = {
    'admin': 'password123',
    'test': '123'
}

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form.get('user')
        password = request.form.get('password')
        
        if user in USERS and USERS[user] == password:
            session['user'] = user
            flash(f'Login successful, welcome {user}!', 'success')
            return redirect(url_for('tasks.view_tasks'))
        else:
            flash('Invalid credentials. Try "admin" and "password123".', 'danger')
            
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    # Since we are not implementing full registration logic, 
    # we'll just flash a message and redirect to login.
    if request.method == 'POST':
        flash('Registration is disabled for this demo. Please use the dummy credentials to log in.', 'info')
        return redirect(url_for('auth.login'))
        
    return render_template('register.html')

@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))
