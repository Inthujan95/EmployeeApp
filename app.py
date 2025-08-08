from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

# Initialize the Flask application and database
app = Flask(__name__)

# Database setup (SQLite for this example)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///payouts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Create Payout model
class Payout(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default="Pending")  # Pending, Completed, Failed
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())

# Create the database
if not os.path.exists("payouts.db"):
    db.create_all()

# API to create a new payout
@app.route('/payouts', methods=['POST'])
def create_payout():
    data = request.get_json()

    # Validate input data
    if 'user_id' not in data or 'amount' not in data:
        return jsonify({'message': 'Missing required fields'}), 400

    payout = Payout(user_id=data['user_id'], amount=data['amount'])
    db.session.add(payout)
    db.session.commit()

    return jsonify({
        'id': payout.id,
        'user_id': payout.user_id,
        'amount': payout.amount,
        'status': payout.status,
        'created_at': payout.created_at
    }), 201

# API to retrieve a payout by ID
@app.route('/payouts/<int:id>', methods=['GET'])
def get_payout(id):
    payout = Payout.query.get_or_404(id)
    return jsonify({
        'id': payout.id,
        'user_id': payout.user_id,
        'amount': payout.amount,
        'status': payout.status,
        'created_at': payout.created_at
    })

# API to update payout status
@app.route('/payouts/<int:id>/status', methods=['PATCH'])
def update_payout_status(id):
    data = request.get_json()
    payout = Payout.query.get_or_404(id)

    if 'status' in data:
        payout.status = data['status']
        db.session.commit()
        return jsonify({
            'id': payout.id,
            'status': payout.status
        })
    else:
        return jsonify({'message': 'Status is required'}), 400

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
