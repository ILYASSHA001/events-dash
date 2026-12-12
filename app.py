from flask import Flask, render_template, request, jsonify
from database import init_db, create_event, get_events

app = Flask(__name__)
init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")


@app.route("/api/events", methods=["POST"])
def add_event():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request data"}), 400

    required_fields = [
        "title",
        "organiser",
        "start_date",
        "format",
        "fee",
        "description"
    ]

    for field in required_fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            return jsonify({
                "error": f"{field} is required"
            }), 400

    event_id = create_event(data)

    return jsonify({
        "success": True,
        "message": "Event created successfully",
        "event_id": event_id
    }), 201

@app.route("/api/events", methods=["GET"])
def list_events():
    return jsonify(get_events())

if __name__ == "__main__":
    app.run(debug=True, port=5001)
