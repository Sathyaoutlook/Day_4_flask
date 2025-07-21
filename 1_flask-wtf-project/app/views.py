from flask import render_template, request, redirect, url_for
from app import app
from app.forms import UserForm

@app.route('/', methods=['GET', 'POST'])
def user_form():
    form = UserForm()
    if request.method == 'GET':
        # Pre-fill the form with default values
        form.name.data = "John Doe"
        form.email.data = "john.doe@example.com"
        form.message.data = "This is a default message."
        form.age.data = 25

    if form.validate_on_submit():
        # Print submitted data to the console
        print("Name:", form.name.data)
        print("Email:", form.email.data)
        print("Message:", form.message.data)
        print("Gender:", form.gender.data)
        print("Country:", form.country.data)
        print("Terms Accepted:", form.terms.data)
        print("Date of Birth:", form.date_of_birth.data)
        print("Age:", form.age.data)

        # Redirect to success page
        return redirect(url_for('success', name=form.name.data))

    return render_template('form.html', form=form)

@app.route('/success/<name>')
def success(name):
    return render_template('success.html', name=name)
