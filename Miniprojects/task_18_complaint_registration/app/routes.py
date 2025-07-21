from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import ComplaintForm
import random

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def register_complaint():
    form = ComplaintForm()
    if form.validate_on_submit():
        complaint_id = random.randint(1000, 9999)
        flash(f"Your complaint has been registered successfully! Complaint ID: {complaint_id}", "success")
        return redirect(url_for('main.register_complaint'))
    return render_template('complaint_registration.html', form=form)
