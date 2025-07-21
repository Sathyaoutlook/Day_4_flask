from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import NewsletterForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def subscribe():
    form = NewsletterForm()
    if form.validate_on_submit():
        flash("Subscribed successfully!", "success")
        return redirect(url_for('main.subscribe'))
    return render_template('subscribe.html', form=form)
