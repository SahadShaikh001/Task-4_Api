from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory user storage (dictionary)
users = {
    1: {"name": "Sahad", "email": "sahad@example.com"},
    2: {"name": "Aisha", "email": "aisha@example.com"}
}

# 🟢 Home Route
@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Flask User API!"}), 200

# 🟢 Get all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# 🟢 Get single user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404

# 🟢 Create new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "Name and email are required"}), 400
    
    new_id = max(users.keys()) + 1 if users else 1
    users[new_id] = {"name": data["name"], "email": data["email"]}
    return jsonify({"message": "User created", "user": users[new_id]}), 201

# 🟡 Update existing user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()
    users[user_id].update(data)
    return jsonify({"message": "User updated", "user": users[user_id]}), 200

# 🔴 Delete user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    del users[user_id]
    return jsonify({"message": "User deleted"}), 200


if __name__ == '__main__':
    app.run(debug=True)
