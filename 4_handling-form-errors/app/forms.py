from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, Length, ValidationError

class ExampleForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required."),
        Length(min=3, message="Name must be at least 3 characters.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    age = IntegerField('Age', validators=[
        DataRequired(message="Age is required.")
    ])
    submit = SubmitField('Submit')
