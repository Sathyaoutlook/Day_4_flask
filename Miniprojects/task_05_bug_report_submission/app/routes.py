from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import BugReportForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def report_bug():
    form = BugReportForm()
    if form.validate_on_submit():
        if form.severity.data == 'low':
            flash("Thank you for reporting the bug. Severity: Low", "success")
        elif form.severity.data == 'medium':
            flash("Thank you for reporting the bug. Severity: Medium", "warning")
        elif form.severity.data == 'high':
            flash("Thank you for reporting the bug. Severity: High", "error")
        return redirect(url_for('main.report_bug'))
    return render_template('bug_report.html', form=form)
