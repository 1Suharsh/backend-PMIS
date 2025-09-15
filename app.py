from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
import os

app = Flask(__name__)
CORS(app)

# ✅ Get MongoDB connection string (must include DB in URI)
MONGO_URI = os.environ.get("MONGODB_URI")

# Connect to MongoDB
client = MongoClient(MONGO_URI)
db = client.get_default_database()  # ✅ Uses DB from the URI automatically

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "message": "Backend is running"})

# ✅ Seed sample internships
@app.route("/api/seed", methods=["POST"])
def seed():
    sample = [
        {
            "id": "1",
            "title": "Data Science Intern",
            "company": "Gov Analytics",
            "location": "New Delhi",
            "skills": ["Python", "ML"]
        },
        {
            "id": "2",
            "title": "Web Dev Intern",
            "company": "Digital India",
            "location": "Bengaluru",
            "skills": ["React", "JS", "CSS"]
        },
        {
            "id": "3",
            "title": "AI Research Intern",
            "company": "National AI Lab",
            "location": "Hyderabad",
            "skills": ["AI", "NLP", "DL"]
        }
    ]
    db.internships.delete_many({})
    db.internships.insert_many(sample)
    return jsonify({"status": "seeded"})

# ✅ Get internships
@app.route("/api/internships", methods=["GET"])
def get_internships():
    internships = list(db.internships.find({}, {"_id": 0}))
    return jsonify(internships)

# ✅ Apply for internship (extra)
@app.route("/api/apply", methods=["POST"])
def apply():
    data = request.json
    db.applications.insert_one(data)
    return jsonify({"status": "application received", "data": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
