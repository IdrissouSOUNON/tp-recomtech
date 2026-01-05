import os
from flask import Flask, request
from pymongo import MongoClient

app = Flask(__name__)

MONGO_URI = os.environ.get("MONGO_URI")
client = MongoClient(MONGO_URI)

db = client["recomtech"]
utilisateurs_col = db["utilisateurs"]
