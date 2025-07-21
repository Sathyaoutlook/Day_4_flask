from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, RadioField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class BugReportForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    bug_description = TextAreaField('Bug Description', validators=[
        DataRequired(message="Bug description is required."),
        Length(min=10, message="Bug description must be at least 10 characters.")
    ])
    severity = RadioField('Severity', choices=[
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], validators=[DataRequired(message="Please select a severity level.")])
    submit = SubmitField('Submit Bug Report')
