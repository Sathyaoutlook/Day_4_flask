from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import DonationForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def donate():
    form = DonationForm()
    if form.validate_on_submit():
        flash(f"Thank you, {form.name.data}, for donating ${form.amount.data} to {form.cause.data}!", "success")
        return redirect(url_for('main.donate'))
    return render_template('donation.html', form=form)
