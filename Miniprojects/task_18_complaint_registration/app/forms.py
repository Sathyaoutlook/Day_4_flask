from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class ComplaintForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    category = SelectField('Category', choices=[
        ('billing', 'Billing Issue'),
        ('technical', 'Technical Issue'),
        ('general', 'General Complaint')
    ], validators=[DataRequired(message="Please select a category.")])
    complaint = TextAreaField('Complaint', validators=[
        DataRequired(message="Complaint is required."),
        Length(min=15, message="Complaint must be at least 15 characters.")
    ])
    submit = SubmitField('Submit Complaint')
