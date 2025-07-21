from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import RegistrationForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        flash("Form submitted successfully!", "success")
        return redirect(url_for('main.register'))
    return render_template('form.html', form=form)
