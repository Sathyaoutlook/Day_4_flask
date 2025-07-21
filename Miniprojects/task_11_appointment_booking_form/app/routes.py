from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import AppointmentForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def book_appointment():
    form = AppointmentForm()
    if form.validate_on_submit():
        flash(f"Appointment booked successfully for {form.date.data} at {form.time.data}.", "success")
        return redirect(url_for('main.book_appointment'))
    return render_template('appointment.html', form=form)
