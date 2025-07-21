from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class SupportTicketForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    email = StringField('Email', validators=[
        DataRequired(message="Email is required."),
        Email(message="Invalid email address.")
    ])
    issue_category = SelectField('Issue Category', choices=[
        ('billing', 'Billing'),
        ('technical', 'Technical'),
        ('general', 'General Inquiry')
    ], validators=[DataRequired(message="Please select an issue category.")])
    description = TextAreaField('Description', validators=[
        DataRequired(message="Description is required."),
        Length(min=25, message="Description must be at least 25 characters.")
    ])
    submit = SubmitField('Submit Ticket')
