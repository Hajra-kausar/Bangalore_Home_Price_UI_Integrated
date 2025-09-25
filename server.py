from flask import Flask, request, jsonify
from utils import get_location_names, get_estimated_price, load_saved_artifacts

app = Flask(__name__)

@app.route('/')
def index():
    return "Welcome to the Home Price Prediction API!"

@app.route('/get-location-names', methods=['GET'])
def location_names():
    response = jsonify({
        'locations': get_location_names()
    })
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

@app.route('/predict_home_price', methods=['POST'])
def predict_house_price():
    try:
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form

        # Check all required fields are present
        if not all(k in data for k in ('location', 'total_sqft', 'bhk', 'bath')):
            return jsonify({'error': 'Missing one or more required fields: location, total_sqft, bhk, bath'}), 400

        total_sqft = float(data['total_sqft'])
        location = data['location']
        bhk = int(data['bhk'])
        bath = int(data['bath'])

        estimated_price = get_estimated_price(location, total_sqft, bhk, bath)

        response = jsonify({
            'estimated_price': estimated_price
        })
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response

    except ValueError:
        return jsonify({'error': 'Invalid data type provided'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    load_saved_artifacts()
    print("Starting Python Flask Server For Home Price Prediction...")
    app.run(host='0.0.0.0', port=8000, debug=True)
