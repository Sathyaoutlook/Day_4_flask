from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import SupportTicketForm
import random

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def support_ticket():
    form = SupportTicketForm()
    if form.validate_on_submit():
        ticket_id = random.randint(1000, 9999)
        flash(f"Your support ticket has been submitted successfully! Ticket ID: {ticket_id}", "success")
        return redirect(url_for('main.support_ticket'))
    return render_template('support_ticket.html', form=form)
