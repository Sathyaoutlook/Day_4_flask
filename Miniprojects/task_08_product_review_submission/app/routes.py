from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import ProductReviewForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def review():
    form = ProductReviewForm()
    if form.validate_on_submit():
        flash("Thank you for your review!", "success")
        return redirect(url_for('main.review'))
    return render_template('review.html', form=form)
