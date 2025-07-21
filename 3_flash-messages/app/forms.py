from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, IntegerField, BooleanField, SubmitField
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
    terms = BooleanField('I agree to the terms and conditions', validators=[
        DataRequired(message="You must agree to the terms and conditions.")
    ])
    submit = SubmitField('Submit')

    # Custom validator for age
    def validate_age(self, age):
        if age.data > 60:
            raise ValidationError("Age must be 60 or below.")
