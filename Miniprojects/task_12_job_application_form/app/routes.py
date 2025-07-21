from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import JobApplicationForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def job_application():
    form = JobApplicationForm()
    if form.validate_on_submit():
        flash(f"Thank you, {form.name.data}, for applying! We will review your application.", "success")
        return redirect(url_for('main.job_application'))
    return render_template('job_application.html', form=form)
