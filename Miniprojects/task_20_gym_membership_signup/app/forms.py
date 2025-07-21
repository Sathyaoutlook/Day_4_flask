from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class GymMembershipForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    age = IntegerField('Age', validators=[
        DataRequired(message="Age is required."),
        NumberRange(min=16, message="You must be at least 16 years old to join.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    plan = SelectField('Plan', choices=[
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly')
    ], validators=[DataRequired(message="Please select a plan.")])
    accept_terms = BooleanField('I accept the terms and conditions', validators=[
        DataRequired(message="You must accept the terms and conditions.")
    ])
    submit = SubmitField('Sign Up')
