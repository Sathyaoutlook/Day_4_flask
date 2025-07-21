from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import PasswordResetForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def reset_password():
    form = PasswordResetForm()
    if form.validate_on_submit():
        flash("Your password has been reset successfully!", "success")
        return redirect(url_for('main.reset_password'))
    return render_template('password_reset.html', form=form)
