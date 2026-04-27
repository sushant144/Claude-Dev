import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

load_dotenv()

MONGO_HOST = os.getenv("MONGO_HOST", "localhost")
MONGO_PORT = int(os.getenv("MONGO_PORT", "27017"))
MONGO_USER = os.getenv("MONGO_INITDB_ROOT_USERNAME", "admin")
MONGO_PASSWORD = os.getenv("MONGO_INITDB_ROOT_PASSWORD", "password")
MONGO_DB = os.getenv("MONGO_INITDB_DATABASE", "testdb")


def get_client():
    uri = f"mongodb://{MONGO_USER}:{MONGO_PASSWORD}@{MONGO_HOST}:{MONGO_PORT}/"
    return MongoClient(uri, serverSelectionTimeoutMS=5000)


def insert_documents(collection, documents):
    result = collection.insert_many(documents)
    print(f"Inserted {len(result.inserted_ids)} documents: {result.inserted_ids}")
    return result.inserted_ids


def find_documents(collection, query=None, projection=None):
    query = query or {}
    docs = list(collection.find(query, projection))
    print(f"Found {len(docs)} documents")
    return docs


def update_document(collection, query, update):
    result = collection.update_one(query, {"$set": update})
    print(f"Matched: {result.matched_count}, Modified: {result.modified_count}")
    return result


def delete_document(collection, query):
    result = collection.delete_one(query)
    print(f"Deleted: {result.deleted_count} document(s)")
    return result


def main():
    client = get_client()

    try:
        client.admin.command("ping")
        print("Connected to MongoDB successfully.")
    except (ConnectionFailure, ServerSelectionTimeoutError) as e:
        print(f"Could not connect to MongoDB: {e}")
        return

    db = client[MONGO_DB]
    collection = db["users"]

    # Insert
    sample_users = [
        {"name": "Alice", "email": "alice@example.com", "age": 30},
        {"name": "Bob",   "email": "bob@example.com",   "age": 25},
        {"name": "Carol", "email": "carol@example.com", "age": 35},
    ]
    insert_documents(collection, sample_users)

    # Read all
    print("\nAll users:")
    users = find_documents(collection, projection={"_id": 0})
    for user in users:
        print(f"  {user}")

    # Update
    print("\nUpdating Bob's age to 26:")
    update_document(collection, {"name": "Bob"}, {"age": 26})

    # Read with filter
    print("\nUsers older than 28:")
    older_users = find_documents(collection, {"age": {"$gt": 28}}, {"_id": 0})
    for user in older_users:
        print(f"  {user}")

    # Delete
    print("\nDeleting Carol:")
    delete_document(collection, {"name": "Carol"})

    # Final state
    print("\nFinal user list:")
    for user in find_documents(collection, projection={"_id": 0}):
        print(f"  {user}")

    # Cleanup demo data
    collection.drop()
    print("\nCollection dropped. Done.")

    client.close()


if __name__ == "__main__":
    main()
