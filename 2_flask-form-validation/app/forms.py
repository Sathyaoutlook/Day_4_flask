from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Length, Email, EqualTo, NumberRange, Optional, Regexp, ValidationError

class RegistrationForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required."),
        Length(min=3, message="Name must be at least 3 characters."),
        Regexp(r'^[a-zA-Z]+$', message="Name must contain only alphabets.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    age = IntegerField('Age', validators=[
        DataRequired(message="Age is required."),
        NumberRange(min=18, max=60, message="Age must be between 18 and 60.")
    ])
    password = PasswordField('Password', validators=[
        DataRequired(message="Password is required."),
        Length(min=6, message="Password must be at least 6 characters.")
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(message="Please confirm your password."),
        EqualTo('password', message="Passwords must match.")
    ])
    submit = SubmitField('Register')

    # Custom validator to block specific email domains
    def validate_email(self, email):
        if email.data.endswith('@test.com'):
            raise ValidationError("Emails from 'test.com' are not allowed.")
