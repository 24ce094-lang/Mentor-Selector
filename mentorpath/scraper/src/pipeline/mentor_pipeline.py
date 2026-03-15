import os
import json
import time
from pymongo import MongoClient, UpdateOne
import requests
from ..common.normalizer import Normalizer
from ..common.validator import validate_mentor

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = os.environ.get("MONGO_DB", "mentorpath")
OPENSEARCH_URL = os.environ.get("OPENSEARCH_URL", "http://localhost:9200")
OPENSEARCH_INDEX = os.environ.get("OPENSEARCH_INDEX", "mentors")


def process_file(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    client = MongoClient(MONGO_URL)
    db = client[DB_NAME]
    coll = db.mentors

    ops = []
    to_index = []

    for item in data:
        mentor = {}
        mentor["institution"] = Normalizer.normalize_text(item.get("institution", ""))
        mentor["name"] = Normalizer.normalize_name(item.get("name", ""))
        mentor["designation"] = Normalizer.normalize_text(item.get("designation", ""))
        mentor["email"] = Normalizer.normalize_email(item.get("email", ""))
        mentor["profile_url"] = Normalizer.normalize_url(item.get("profile_url", ""))
        mentor["image"] = Normalizer.normalize_url(item.get("image", ""))
        mentor["source"] = item.get("source", "scraped")

        valid, errors = validate_mentor(mentor)
        if not valid:
            print(f"Skipping invalid mentor {mentor.get('name')}: {errors}")
            continue

        # upsert by profile_url if available else by name+institution
        query = {"profile_url": mentor["profile_url"]} if mentor["profile_url"] else {"name": mentor["name"], "institution": mentor["institution"]}

        ops.append(UpdateOne(query, {"$set": mentor, "$setOnInsert": {"createdAt": time.time()}}, upsert=True))
        to_index.append((query, mentor))

    if ops:
        res = coll.bulk_write(ops)
        print("Mongo bulk_write result:", res.bulk_api_result)

    # index into OpenSearch
    for q, doc in to_index:
        # determine id: use profile_url or generated id from mongo
        # simple approach: use name_institution slug
        doc_id = (doc.get("profile_url") or (doc.get("name") + "-" + doc.get("institution"))).replace(" ", "_")[:200]
        url = f"{OPENSEARCH_URL}/{OPENSEARCH_INDEX}/_doc/{doc_id}"
        try:
            r = requests.put(url, json=doc, timeout=10)
            if r.status_code not in (200,201):
                print("OpenSearch index error:", r.status_code, r.text)
        except Exception as e:
            print("OpenSearch error:", e)

    client.close()


def process_all_scraper_outputs(folder="."):
    for fname in os.listdir(folder):
        if fname.endswith("_faculty.json"):
            path = os.path.join(folder, fname)
            print("Processing", path)
            process_file(path)


if __name__ == "__main__":
    process_all_scraper_outputs(".")
