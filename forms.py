from wtforms import StringField, TextAreaField, SelectField, DateField
from wtforms.validators import DataRequired
from flask_wtf import FlaskForm

class TaskForm(FlaskForm):
    title = StringField('Name your Task', validators=[DataRequired()])
    due_date = DateField(label=None, validators=None, format='%Y-%m-%d')
    description = TextAreaField('Description', validators=None)
    status = SelectField('Status', choices=[('todo', 'To Do'), ('doing', 'In Progress'), ('done', 'Done')], validators=None)
    
    