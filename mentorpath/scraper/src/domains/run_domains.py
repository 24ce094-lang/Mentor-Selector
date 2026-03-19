import os
from pymongo import MongoClient
import sys

# Ensure we are running from the scraper root or add it to path
current_dir = os.path.dirname(os.path.abspath(__file__))
scraper_root = os.path.abspath(os.path.join(current_dir, '../../'))
if scraper_root not in sys.path:
    sys.path.insert(0, scraper_root)

try:
    from src.domains.data_science_scraper import scrape_data_science
    from src.domains.ai_scraper import scrape_ai
    from src.domains.web_dev_scraper import scrape_web_dev
    from src.domains.ml_scraper import scrape_ml
    from src.domains.cloud_computing_scraper import scrape_cloud_computing
except ImportError as e:
    print(f"Import Error: {e}")
    print("Ensure you are running the script from within the scraper directory or that the path is set correctly.")
    sys.exit(1)

def main():
    # MongoDB Connection
    # Use environment variable or fallback to localhost
    mongo_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/mentorpath")
    
    print(f"Connecting to MongoDB at {mongo_uri}...")
    try:
        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
        # Trigger a connection to check if server is up
        client.server_info()
    except Exception as e:
        print(f"Could not connect to MongoDB: {e}")
        print("Please ensure MongoDB is running.")
        sys.exit(1)

    db = client.get_database()
    domains_collection = db.domains

    print("Starting Domain Scraping Pipeline...")


    scrapers = [
        scrape_data_science,
        scrape_ai,
        scrape_web_dev,
        scrape_ml,
        scrape_cloud_computing
    ]

    for scraper in scrapers:
        try:
            data = scraper()
            if data:
                # Upsert data using name as unique key
                result = domains_collection.update_one(
                    {"name": data["name"]},
                    {"$set": data},
                    upsert=True
                )
                if result.upserted_id:
                    print(f"Successfully added new domain: {data['name']}")
                else:
                    print(f"Successfully updated domain: {data['name']}")
        except Exception as e:
            print(f"Error in scraping pipeline: {e}")

    print("Scraping completed.")
    client.close()

if __name__ == "__main__":
    main()
