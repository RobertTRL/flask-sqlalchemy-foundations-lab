# server/app.py
#!/usr/bin/env python3

from flask import Flask, make_response
from flask_migrate import Migrate
from models import db, Earthquake

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

migrate = Migrate(app, db)
db.init_app(app)


@app.route('/')
def index():
    body = {'message': 'Flask SQLAlchemy Lab 1'}
    return make_response(body, 200)

# Add views here
@app.route('/earthquakes/<int:id>', methods=['GET'])
def get_earthquake_by_id(id):
    earthquake_item = Earthquake.query.filter(Earthquake.id == id).first()

    if not earthquake_item: 
        return make_response({"message" : f"Earthquake {id} not found."}, 404)
    
    body = {
        "id" : earthquake_item.id,
        "location" : earthquake_item.location,
        "magnitude" : earthquake_item.magnitude,
        "year" : earthquake_item.year
    }

    return make_response(body, 200)

@app.route('/earthquakes/magnitude/<float:magnitude>', methods=['GET'])
def get_magnitudes(magnitude):
    magnitudes = Earthquake.query.filter_by(Earthquake.magnitude >= magnitude).all()

    count = 0
    quakes = []

    response = {
        "count" : count,
        "quakes": quakes
    }

    if not magnitude:
        return make_response(response, 200)
    
    for item in magnitudes:
        count += 1
        body = {
            "id" : item.id,
            "location" : item.location,
            "magnitude" : item.magnitude,
            "year" : item.year
        }
        quakes.append(body)

    return make_response(response, 200)

if __name__ == '__main__':
    app.run(port=5555, debug=True)
