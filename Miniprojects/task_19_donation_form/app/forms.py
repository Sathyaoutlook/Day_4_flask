from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class DonationForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    amount = IntegerField('Donation Amount', validators=[
        DataRequired(message="Donation amount is required."),
        NumberRange(min=10, message="Donation amount must be at least $10.")
    ])
    cause = SelectField('Cause', choices=[
        ('education', 'Education'),
        ('healthcare', 'Healthcare'),
        ('environment', 'Environment')
    ], validators=[DataRequired(message="Please select a cause.")])
    submit = SubmitField('Donate')
