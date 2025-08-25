from flask import Flask, jsonify, request
from utils.helper import *

app = Flask(__name__)

@app.route('/lru', methods=['POST'])
def add_item():
    key = request.form.get('key')
    value = request.form.get('value')
    if not key or not value:
        return jsonify({'error': 'Key and value are required'}), 400
    add_process(key, value)
    return jsonify({'message': 'Successfully added'}), 201
    
@app.route('/lru', methods=['GET'])
def get_item():
    key = request.args.get('key')
    try:
        result = get_process(key)
        return jsonify({'result': result}), 200
    except KeyError:
        return jsonify({'error': 'Key not found'}), 404

@app.route('/lru', methods=['PUT'])
def update_item():
    key = request.form.get('key')
    value = request.form.get('value')
    if not key or not value:
        return jsonify({'error': 'Key and value are required'}), 400
    try:
        update_process(key, value)
        return jsonify({'message': 'Successfully updated'}), 200
    except KeyError:
        return jsonify({'error': 'Key not found'}), 404

@app.route('/lru', methods=['DELETE'])
def delete_item():
    key = request.form.get('key')
    if not key:
        return jsonify({'error': 'Key is required'}), 400
    try:
        remove_process(key)
        return jsonify({'message': 'Successfully deleted'}), 200
    except KeyError:
        return jsonify({'error': 'Key not found'}), 404


# main driver function
if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)