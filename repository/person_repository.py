from typing import Dict, List, Optional
import mongo_client


class PersonRepository:
    """Repository responsible for direct MongoDB operations for persons."""

    def __init__(self, client=None):
        self.client = client or mongo_client.get_client()
        self.db = self.client[mongo_client.MONGO_DB]
        self.collection = self.db["persons"]

    def seed_if_empty(self, sample_persons: Dict[int, Dict]):
        if self.collection.count_documents({}) == 0:
            docs = []
            for pid, pdata in sample_persons.items():
                doc = {"_id": pid}
                doc.update(pdata)
                docs.append(doc)
            if docs:
                self.collection.insert_many(docs)

    def list(self, limit: Optional[int] = None) -> List[Dict]:
        cursor = self.collection.find({}, {"_id": 0})
        if limit:
            cursor = cursor.limit(limit)
        return list(cursor)

    def get_by_id(self, person_id: int) -> Optional[Dict]:
        return self.collection.find_one({"_id": person_id}, {"_id": 0})

    def create(self, person_id: int, payload: Dict) -> Dict:
        payload_with_id = dict(payload)
        payload_with_id["_id"] = person_id
        self.collection.insert_one(payload_with_id)
        payload = dict(payload_with_id)
        payload.pop("_id", None)
        return payload

    def update(self, person_id: int, update: Dict) -> Optional[Dict]:
        if not update:
            return self.get_by_id(person_id)
        self.collection.update_one({"_id": person_id}, {"$set": update})
        return self.get_by_id(person_id)

    def delete(self, person_id: int) -> int:
        res = self.collection.delete_one({"_id": person_id})
        return res.deleted_count

    def find_by_name(self, name: str) -> Optional[Dict]:
        query = {"name": {"$regex": f"^{name}$", "$options": "i"}}
        return self.collection.find_one(query, {"_id": 0})

    def close(self):
        try:
            self.client.close()
        except Exception:
            pass
