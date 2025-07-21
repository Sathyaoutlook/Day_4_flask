from flask import Blueprint, render_template, flash, redirect, url_for
from .forms import HotelBookingForm

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def book_room():
    form = HotelBookingForm()
    if form.validate_on_submit():
        flash(f"Booking for {form.full_name.data} confirmed: {form.nights.data} nights in a {form.room_type.data}.", "success")
        return redirect(url_for('main.book_room'))
    return render_template('hotel_booking.html', form=form)
