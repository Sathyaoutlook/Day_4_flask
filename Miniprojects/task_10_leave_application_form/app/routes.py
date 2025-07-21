from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import LeaveApplicationForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def leave_application():
    form = LeaveApplicationForm()
    if form.validate_on_submit():
        duration = (form.end_date.data - form.start_date.data).days
        flash(f"Leave application submitted successfully for {duration} days.", "success")
        return redirect(url_for('main.leave_application'))
    return render_template('leave_application.html', form=form)
