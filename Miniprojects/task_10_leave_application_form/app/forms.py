from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, SubmitField
from wtforms.validators import DataRequired, ValidationError

class LeaveApplicationForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired(message="Name is required.")
    ])
    department = StringField('Department', validators=[
        DataRequired(message="Department is required.")
    ])
    reason = TextAreaField('Reason', validators=[
        DataRequired(message="Reason is required.")
    ])
    start_date = DateField('Start Date', validators=[
        DataRequired(message="Start Date is required.")
    ])
    end_date = DateField('End Date', validators=[
        DataRequired(message="End Date is required.")
    ])
    submit = SubmitField('Apply for Leave')

    def validate_end_date(self, end_date):
        if self.start_date.data and end_date.data and end_date.data < self.start_date.data:
            raise ValidationError("End Date cannot be earlier than Start Date.")
