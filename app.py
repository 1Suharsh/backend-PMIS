from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
import os

app = Flask(__name__)

# ✅ Allow requests from your frontend (Vercel)
CORS(app, resources={r"/*": {"origins": "*"}})

# MongoDB connection
MONGO_URI = os.environ.get("MONGODB_URI", "mongodb://localhost:27017/")
DB_NAME = os.environ.get("DB_NAME", "pmis_db")
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

@app.route("/")
def home():
    return {"status": "ok", "message": "Backend is running"}

@app.route("/api/internships", methods=["GET"])
def get_internships():
    internships = list(db.internships.find({}, {"_id": 0}))
    return jsonify(internships)

@app.route("/api/internship/<id>", methods=["GET"])
def get_internship(id):
    internship = db.internships.find_one({"id": id}, {"_id": 0})
    if internship:
        return jsonify(internship)
    return jsonify({"error": "Not found"}), 404

@app.route("/api/apply", methods=["POST"])
def apply_internship():
    data = request.json
    db.applications.insert_one(data)
    return jsonify({"status": "success"}), 201

@app.route("/api/seed", methods=["POST"])
def seed():
    sample = [
        {"id": "1", "title": "Data Science Intern", "company": "Gov Analytics", "location": "New Delhi", "skills": ["Python", "ML"]},
        {"id": "2", "title": "Web Dev Intern", "company": "Digital India", "location": "Bengaluru", "skills": ["React", "JS", "CSS"]},
        {"id": "3", "title": "AI Research Intern", "company": "National AI Lab", "location": "Hyderabad", "skills": ["AI", "NLP", "DL"]}
    ]
    db.internships.delete_many({})
    db.internships.insert_many(sample)
    return jsonify({"status": "seeded"})
