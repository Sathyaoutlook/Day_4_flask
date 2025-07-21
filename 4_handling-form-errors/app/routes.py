from flask import Blueprint, render_template, flash, redirect, url_for, request
from .forms import ExampleForm
import logging

main = Blueprint('main', __name__)

# Configure logging
logging.basicConfig(level=logging.DEBUG)

@main.route('/', methods=['GET', 'POST'])
def example():
    form = ExampleForm()
    if form.validate_on_submit():
        flash("Form submitted successfully!", "success")
        return redirect(url_for('main.example'))
    
    # Log form errors in the terminal
    if form.errors:
        logging.debug("Form Errors: %s", form.errors)
    
    return render_template('example.html', form=form)
