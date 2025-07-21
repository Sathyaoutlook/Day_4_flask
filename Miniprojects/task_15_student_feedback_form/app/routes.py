from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import FeedbackForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def feedback():
    form = FeedbackForm()
    if form.validate_on_submit():
        if form.rating.data < 5:
            flash("Thank you for your feedback! We'll work on improving.", "warning")
        else:
            flash("Thank you for your positive feedback!", "success")
        return redirect(url_for('main.feedback'))
    return render_template('feedback.html', form=form)
