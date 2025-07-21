from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import ExampleForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def example():
    form = ExampleForm()
    if form.validate_on_submit():
        # Flash success message
        flash(f"Form submitted successfully! Welcome, {form.name.data}.", "success")
        
        # Flash a different message based on age
        if form.age.data > 60:
            flash("You are above the age limit!", "warning")
        else:
            flash("Your age is within the acceptable range.", "success")
        
        return redirect(url_for('main.example'))
    
    # Flash error message for invalid email
    if form.email.errors:
        flash("Invalid email entered. Please try again.", "error")
    
    # Flash warning if terms are not checked
    if form.terms.errors:
        flash("You must agree to the terms and conditions.", "warning")
    
    return render_template('example.html', form=form)
