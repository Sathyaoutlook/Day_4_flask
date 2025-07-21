from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import EnrollmentForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def enroll():
    form = EnrollmentForm()
    if form.validate_on_submit():
        flash(f"Hi {form.student_name.data}, you enrolled in {form.course.data}!", "success")
        return redirect(url_for('main.enroll'))
    return render_template('enroll.html', form=form)
