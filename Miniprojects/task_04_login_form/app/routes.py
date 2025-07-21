from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import LoginForm

main = Blueprint('main', __name__)

# Dummy credentials
DUMMY_EMAIL = "user@example.com"
DUMMY_PASSWORD = "password123"

@main.route('/', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        if form.email.data == DUMMY_EMAIL and form.password.data == DUMMY_PASSWORD:
            flash("Login successful!", "success")
            return redirect(url_for('main.login'))
        else:
            flash("Invalid credentials. Please try again.", "error")
    return render_template('login.html', form=form)
