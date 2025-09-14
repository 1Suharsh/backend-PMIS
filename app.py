
from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)
CORS(app)

MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "pmis_db")
client = MongoClient(MONGODB_URI) if MONGODB_URI else None
db = client[DB_NAME] if client else None

@app.route("/api/seed", methods=["POST"])
def seed():
    sample=[{"title":"Data Science Intern","company":"Gov Analytics","location":"Delhi","skills":["Python","ML"]},
            {"title":"Web Dev Intern","company":"Digital India","location":"Bangalore","skills":["HTML","CSS"]}]
    db.internships.delete_many({})
    db.internships.insert_many(sample)
    return jsonify({"status":"ok","count":len(sample)})

@app.route("/api/internships")
def internships():
    items=list(db.internships.find())
    for i in items: i["id"]=str(i.pop("_id"))
    return jsonify(items)

@app.route("/api/internship/<id>")
def internship(id):
    try:
        doc=db.internships.find_one({"_id":ObjectId(id)})
        if not doc: return jsonify({"error":"Not found"}),404
        doc["id"]=str(doc.pop("_id"))
        return jsonify(doc)
    except: return jsonify({"error":"bad id"}),400

@app.route("/api/apply", methods=["POST"])
def apply():
    data=request.json
    db.applications.insert_one(data)
    return jsonify({"status":"ok"})

@app.route("/")
def home():
    return {"status": "ok", "message": "Backend is running"}

