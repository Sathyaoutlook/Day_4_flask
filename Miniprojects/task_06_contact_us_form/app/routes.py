from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import ContactForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        flash("Thank you for contacting us! We will get back to you soon.", "success")
        return redirect(url_for('main.contact'))
    return render_template('contact.html', form=form)
