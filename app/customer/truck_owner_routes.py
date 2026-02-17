from flask import render_template, request, redirect, flash, session, url_for, make_response, jsonify
from app.models import TruckOwner, Truck, Review, Booking, Customer, Payment, BookingTruck, db
from . import customer_bp

@customer_bp.route('/truck_owner/dashboard')
def truck_owner_dashboard():
    if 'truck_owner_id' not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for('auth.truck_owner_login'))

    truck_owner_id = session['truck_owner_id']
    
    # Get truck owner details
    truck_owner = TruckOwner.query.get(truck_owner_id)
    
    # Get all trucks owned by this truck owner
    trucks = Truck.query.filter_by(TruckOwnerID=truck_owner_id).all()
    
    # Get all bookings assigned to this truck owner's trucks
    assigned_bookings = []
    if trucks:
        assigned_bookings = db.session.query(Booking, Customer, Payment, Truck).join(
            BookingTruck, Booking.BookingID == BookingTruck.BookingID
        ).join(
            Truck, BookingTruck.TruckID == Truck.TruckID
        ).join(
            Customer, Booking.CustomerID == Customer.CustomerID
        ).outerjoin(
            Payment, Booking.BookingID == Payment.BookingID
        ).filter(Truck.TruckOwnerID == truck_owner_id).all()
    
    # Get booking IDs that have reviews
    booking_ids_with_reviews = []
    if assigned_bookings:
        booking_ids = [booking_data[0].BookingID for booking_data in assigned_bookings]
        booking_ids_with_reviews = db.session.query(Review.BookingID).filter(
            Review.BookingID.in_(booking_ids),
            Review.ReviewType == 'Truck'
        ).distinct().all()
        booking_ids_with_reviews = [row[0] for row in booking_ids_with_reviews]
    
    response = make_response(render_template('customer/truck_owner_dashboard.html', 
                                           truck_owner=truck_owner,
                                           trucks=trucks,
                                           assigned_bookings=assigned_bookings,
                                           booking_ids_with_reviews=booking_ids_with_reviews))
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '-1'
    return response

@customer_bp.route('/truck_owner/toggle_truck_status/<int:truck_id>', methods=['POST'])
def toggle_truck_status(truck_id):
    if 'truck_owner_id' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    truck = Truck.query.filter_by(TruckID=truck_id, TruckOwnerID=session['truck_owner_id']).first()
    if not truck:
        return jsonify({'success': False, 'message': 'Truck not found'}), 404
    
    try:
        truck.IsActive = not truck.IsActive
        db.session.commit()
        status = 'Active' if truck.IsActive else 'Inactive'
        return jsonify({'success': True, 'status': status, 'isActive': truck.IsActive})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

@customer_bp.route('/truck_owner/add_truck', methods=['POST'])
def add_truck():
    if 'truck_owner_id' not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for('auth.truck_owner_login'))

    truck_number = request.form.get('truckNumber')
    truck_type = request.form.get('truckType')
    truck_owner_id = session['truck_owner_id']

    if not truck_number or not truck_type:
        flash("All fields are required.", "danger")
        return redirect(url_for('customer.truck_owner_dashboard'))

    # Check if truck number already exists
    existing_truck = Truck.query.filter_by(TruckNumber=truck_number).first()
    if existing_truck:
        flash("Truck number already exists. Please use a different number.", "danger")
        return redirect(url_for('customer.truck_owner_dashboard'))

    try:
        new_truck = Truck(
            truck_owner_id=truck_owner_id,
            truck_number=truck_number,
            truck_type=truck_type
        )
        db.session.add(new_truck)
        db.session.commit()
        flash("Truck added successfully!", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Error adding truck: {str(e)}", "danger")

    return redirect(url_for('customer.truck_owner_dashboard'))

@customer_bp.route('/truck_owner/booking-review/<int:booking_id>')
def booking_review(booking_id):
    if 'truck_owner_id' not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for('auth.truck_owner_login'))
    
    # Get only truck reviews for this booking
    reviews = db.session.query(Review, Customer).join(
        Customer, Review.CustomerID == Customer.CustomerID
    ).filter(Review.BookingID == booking_id, Review.ReviewType == 'Truck').all()
    
    booking = Booking.query.get(booking_id)
    
    return render_template('customer/truck_owner_booking_review.html', reviews=reviews, booking=booking)

@customer_bp.route('/truck_owner/all-reviews')
def all_reviews():
    if 'truck_owner_id' not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for('auth.truck_owner_login'))
    
    truck_owner_id = session['truck_owner_id']
    
    # Get only truck reviews for this truck owner's trucks
    reviews = db.session.query(Review, Customer, Booking, Truck).join(
        Customer, Review.CustomerID == Customer.CustomerID
    ).join(
        Booking, Review.BookingID == Booking.BookingID
    ).join(
        BookingTruck, Booking.BookingID == BookingTruck.BookingID
    ).join(
        Truck, BookingTruck.TruckID == Truck.TruckID
    ).filter(Truck.TruckOwnerID == truck_owner_id, Review.ReviewType == 'Truck').all()
    
    return render_template('customer/truck_owner_all_reviews.html', reviews=reviews)
