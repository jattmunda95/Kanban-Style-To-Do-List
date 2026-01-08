from flask_sqlalchemy import SQLAlchemy
from datetime import datetime



db = SQLAlchemy()

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    date_posted = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    description = db.Column(db.Text)
    due_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), nullable=False, default="pending")
    

    def __repr__(self):
        return 'Task #' + str(self.id) + "\nName: " + self.title
    


