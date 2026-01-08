from flask import Flask, render_template, request, redirect, url_for
from flask_wtf import FlaskForm
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from models import Task, db
from forms import TaskForm
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", os.urandom(24))
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"

db.init_app(app)


def main():
    app.run(debug=True)

@app.route('/')
def index():
    tasks_todo = Task.query.filter(Task.status == "todo").all()
    tasks_doing = Task.query.filter(Task.status == "doing").all()
    tasks_done = Task.query.filter(Task.status == "done").all()
        
    return render_template(
        "board.html",
        tasks_todo=tasks_todo,
        tasks_doing=tasks_doing,
        tasks_done=tasks_done
    )

@app.route("/board", methods=["POST"])
def board():
    title = request
    

@app.route("/task", methods=["GET", "POST"])
@app.route("/task/<int:task_id>", methods=["GET", "POST"])
def task(task_id=None): # default no task id needed | task_id passed from the page on click
    task_obj = None # task container init
    if task_id:
        task_obj = Task.query.get_or_404(task_id) # task with correct id in container
    
    task_form = TaskForm() # form obj made
    
    if task_form.validate_on_submit(): #  if form submitted
        # Check if task already exists
        # if exists
        if task_obj:
            # Update existing task
            task_obj.title = task_form.title.data
            task_obj.description = task_form.description.data
            task_obj.due_date = task_form.due_date.data
            task_obj.status = task_form.status.data
        else:
            # Create new task
            task_obj = Task(
                title=task_form.title.data,
                description=task_form.description.data,
                due_date=task_form.due_date.data,
                status=task_form.status.data
            )
            db.session.add(task_obj)
        
        db.session.commit()
        return redirect(url_for('index'))
    
    # Prefill form with existing task data
    elif task_obj:
        task_form.title.data = task_obj.title
        task_form.description.data = task_obj.description
        task_form.due_date.data = task_obj.due_date
        task_form.status.data = task_obj.status
    
    return render_template("task.html", form=task_form, task=task_obj)



if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    main()