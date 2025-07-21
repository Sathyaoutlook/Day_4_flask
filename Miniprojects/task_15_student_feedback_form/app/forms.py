from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class FeedbackForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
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
    rating = IntegerField('Rating (1-10)', validators=[
        DataRequired(message="Rating is required."),
        NumberRange(min=1, max=10, message="Rating must be between 1 and 10.")
    ])
    suggestion = TextAreaField('Suggestions (Optional)')
    submit = SubmitField('Submit Feedback')
