from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class HotelBookingForm(FlaskForm):
    full_name = StringField('Full Name', validators=[
        DataRequired(message="Full Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    room_type = SelectField('Room Type', choices=[
        ('single', 'Single Room'),
        ('double', 'Double Room'),
        ('suite', 'Suite')
    ], validators=[DataRequired(message="Please select a room type.")])
    nights = IntegerField('Number of Nights', validators=[
        DataRequired(message="Number of nights is required."),
        NumberRange(min=1, message="Number of nights must be at least 1.")
    ])
    submit = SubmitField('Book Room')
