from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import GymMembershipForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def signup():
    form = GymMembershipForm()
    if form.validate_on_submit():
        flash(f"Welcome to our gym, {form.name.data}! You have signed up for the {form.plan.data} plan.", "success")
        return redirect(url_for('main.signup'))
    return render_template('gym_signup.html', form=form)
