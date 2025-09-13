from flask import Flask, request, jsonify
import functools

app = Flask(__name__)

# Buggy logging decorator
def log_request(func):
    def wrapper(*args, **kwargs):
        print(f"Logging: {request.method} {request.path}")
        return func(*args, **kwargs)
    return wrapper

# Buggy auth decorator
def require_auth(func):
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization')
        if token != 'secret-token':
            return jsonify({'error': 'Unauthorized'}), 401
        return func(*args, **kwargs)
    return wrapper

@app.route('/public')
@log_request
def public():
    return jsonify({'message': 'This is a public endpoint.'})

@app.route('/private')
@log_request
@require_auth
# Paradox: logging decorator interferes with auth
# (e.g., auth not checked, or logging not performed)
def private():
    return jsonify({'message': 'This is a private endpoint.'})

@app.route('/paradox')
@require_auth
@log_request
# Paradox: order of decorators changes behavior
# (e.g., logging happens before auth, or vice versa)
def paradox():
    return jsonify({'message': 'This is the paradox endpoint.'})

if __name__ == '__main__':
    app.run(debug=True)
