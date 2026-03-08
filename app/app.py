from flask import Flask, request, jsonify

app = Flask(__name__)

students = []

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    students.append(data)
    return jsonify({"message": "Student added"}), 201

@app.route('/stats')
def stats():
    return jsonify({"total_students": len(students)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
