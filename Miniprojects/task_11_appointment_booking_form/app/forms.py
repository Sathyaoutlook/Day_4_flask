from flask_wtf import FlaskForm
from wtforms import StringField, DateField, TimeField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email

class AppointmentForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    date = DateField('Date', validators=[
        DataRequired(message="Date is required.")
    ])
    time = TimeField('Time', validators=[
        DataRequired(message="Time is required.")
    ])
    purpose = TextAreaField('Purpose', validators=[
        DataRequired(message="Purpose is required.")
    ])
    submit = SubmitField('Book Appointment')
