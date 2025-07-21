from flask_wtf import FlaskForm
from wtforms import StringField, RadioField, SelectField, BooleanField, PasswordField, TextAreaField, DateField, IntegerField
from wtforms.validators import DataRequired, Email, EqualTo

class UserForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    message = TextAreaField('Message', validators=[DataRequired()])
    gender = RadioField('Gender', choices=[('male', 'Male'), ('female', 'Female')], validators=[DataRequired()])
    country = SelectField('Country', choices=[('us', 'United States'), ('in', 'India'), ('uk', 'United Kingdom')], validators=[DataRequired()])
    terms = BooleanField('I accept the terms and conditions', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password', message='Passwords must match')])
    date_of_birth = DateField('Date of Birth', format='%Y-%m-%d', validators=[DataRequired()])
    age = IntegerField('Age', validators=[DataRequired()])
