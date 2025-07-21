from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class ProductReviewForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    rating = IntegerField('Rating (1-5)', validators=[
        DataRequired(message="Rating is required."),
        NumberRange(min=1, max=5, message="Rating must be between 1 and 5.")
    ])
    review_message = TextAreaField('Review Message', validators=[
        DataRequired(message="Review message is required.")
    ])
    submit = SubmitField('Submit Review')
