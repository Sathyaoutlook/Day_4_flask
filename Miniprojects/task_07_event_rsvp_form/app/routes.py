from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import RSVPForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def rsvp():
    form = RSVPForm()
    if form.validate_on_submit():
        if form.will_attend.data:
            flash(f"Thank you, {form.name.data}, for confirming your attendance!", "success")
        else:
            flash(f"Sorry to miss you, {form.name.data}.", "warning")
        return redirect(url_for('main.rsvp'))
    return render_template('rsvp.html', form=form)
