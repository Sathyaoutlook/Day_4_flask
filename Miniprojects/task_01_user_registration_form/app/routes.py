from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import RegistrationForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        flash(f"Welcome, {form.full_name.data}! Registration successful.", "success")
        return redirect(url_for('main.register'))
    return render_template('register.html', form=form)
