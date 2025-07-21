from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class EnrollmentForm(FlaskForm):
    student_name = StringField('Student Name', validators=[
        DataRequired(message="Student Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    course = SelectField('Course', choices=[
        ('python', 'Python Programming'),
        ('data_science', 'Data Science'),
        ('web_dev', 'Web Development')
    ], validators=[DataRequired(message="Please select a course.")])
    age = IntegerField('Age', validators=[
        DataRequired(message="Age is required."),
        NumberRange(min=18, max=60, message="Age must be between 18 and 60.")
    ])
    submit = SubmitField('Enroll')
