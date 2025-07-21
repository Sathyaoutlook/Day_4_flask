from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, URL, NumberRange

class JobApplicationForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    resume_url = StringField('Resume URL', validators=[
        DataRequired(message="Resume URL is required."),
        URL(message="Invalid URL.")
    ])
    experience = IntegerField('Experience (in years)', validators=[
        DataRequired(message="Experience is required."),
        NumberRange(min=0, message="Experience must be 0 or more.")
    ])
    submit = SubmitField('Submit Application')
