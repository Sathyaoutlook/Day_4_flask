from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Email

class ContactForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    subject = StringField('Subject', validators=[
        DataRequired(message="Subject is required.")
    ])
    message = TextAreaField('Message', validators=[
        DataRequired(message="Message is required."),
        Length(min=20, message="Message must be at least 20 characters.")
    ])
    submit = SubmitField('Send Message')
