from flask_wtf import FlaskForm
from wtforms import IntegerField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, NumberRange

class SurveyForm(FlaskForm):
    age = IntegerField('Age', validators=[
        DataRequired(message="Age is required."),
        NumberRange(min=18, max=100, message="Age must be between 18 and 100.")
    ])
    gender = SelectField('Gender', choices=[
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], validators=[DataRequired(message="Please select your gender.")])
    favorite_product = SelectField('Favorite Product', choices=[
        ('product_a', 'Product A'),
        ('product_b', 'Product B'),
        ('product_c', 'Product C')
    ], validators=[DataRequired(message="Please select your favorite product.")])
    feedback = TextAreaField('Feedback', validators=[
        DataRequired(message="Feedback is required.")
    ])
    submit = SubmitField('Submit Survey')
