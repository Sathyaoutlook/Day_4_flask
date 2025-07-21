from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import SurveyForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def survey():
    form = SurveyForm()
    if form.validate_on_submit():
        flash("Thanks for participating in the survey!", "success")
        return redirect(url_for('main.survey'))
    return render_template('survey.html', form=form)
