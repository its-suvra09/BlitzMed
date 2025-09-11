from app import db
from flask_login import UserMixin
from datetime import datetime


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    firebase_uid = db.Column(db.String(128), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    bookings = db.relationship('Booking', backref='user', lazy=True)

    def __repr__(self):
        return f'<User {self.email}>'


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.String(50), unique=True, nullable=False)
    
    # Patient Information
    patient_name = db.Column(db.String(100), nullable=False)
    contact_number = db.Column(db.String(20), nullable=False)
    
    # Emergency Contact Information
    emergency_contact_name = db.Column(db.String(100))
    emergency_contact_phone = db.Column(db.String(20))
    
    # Location Information
    pickup_location = db.Column(db.Text, nullable=False)
    destination = db.Column(db.Text, nullable=False)
    
    # Service Information
    service_type = db.Column(db.String(50), nullable=False)  # ALS, BLS, Transport, Air
    urgency_level = db.Column(db.String(20), nullable=False)  # Emergency, Urgent, Routine
    
    # Booking Status
    status = db.Column(db.String(20), default='pending')  # pending, confirmed, in_progress, completed, cancelled
    
    # User Information
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    user_email = db.Column(db.String(120), nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Additional Information
    special_instructions = db.Column(db.Text)
    estimated_cost = db.Column(db.Float)
    
    def __repr__(self):
        return f'<Booking {self.booking_id}>'

    def to_dict(self):
        return {
            'id': self.id,
            'booking_id': self.booking_id,
            'patient_name': self.patient_name,
            'contact_number': self.contact_number,
            'pickup_location': self.pickup_location,
            'destination': self.destination,
            'service_type': self.service_type,
            'urgency_level': self.urgency_level,
            'status': self.status,
            'user_email': self.user_email,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'special_instructions': self.special_instructions,
            'estimated_cost': self.estimated_cost
        }