"""
Quick script to show MongoDB collection counts per institution
"""
from pymongo import MongoClient
import os

MONGO_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGODB_DATABASE", "mentorpath")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

institutions = [
    ("IIT Bombay", "iit_bombay"),
    ("IIT Roorkee", "iit_roorkee"),
    ("IIT Gandhinagar", "iit_gandhinagar"),
]

print("\n" + "="*60)
print("MENTOR COLLECTIONS IN MONGODB")
print("="*60)

total = 0
for inst_name, coll_name in institutions:
    try:
        coll = db[coll_name]
        count = coll.count_documents({})
        total += count
        print(f"{inst_name:25} → {coll_name:20} : {count} records")
    except Exception as e:
        print(f"{inst_name:25} → {coll_name:20} : ERROR - {e}")

print("="*60)
print(f"{'TOTAL':25} → {total} records")
print("="*60 + "\n")

client.close()
