from app import create_app, db
from app.models import Task # Import Task model to ensure it is known to SQLAlchemy

app = create_app()

# Function to run before the first request, creating the database tables
with app.app_context():
    db.create_all()
    print("Database tables created successfully.")

if __name__ == '__main__':
    # Running the app in debug mode
    app.run(debug=True)
