from typing import Dict, Optional, List


class PersonService:
    """Service layer implementing business logic for person operations."""

    def __init__(self, repository):
        self.repo = repository

    def list_persons(self, limit: Optional[int] = 2) -> List[Dict]:
        return self.repo.list(limit=limit)

    def get_person(self, person_id: int) -> Dict:
        doc = self.repo.get_by_id(person_id)
        if doc:
            return {"status": 200, "data": doc}
        return {"status": 204, "message": "Person not found"}

    def create_person(self, person_id: int, payload: Dict) -> Dict:
        existing = self.repo.get_by_id(person_id)
        if existing:
            return {"error": "Person with this ID already exists."}
        created = self.repo.create(person_id, payload)
        return {"status": 200, "data": created}

    def update_person(self, person_id: int, payload: Dict) -> Dict:
        existing = self.repo.get_by_id(person_id)
        if not existing:
            return {"error": "Person not found."}
        updated = self.repo.update(person_id, payload)
        return {"status": 200, "data": updated}

    def delete_person(self, person_id: int) -> Dict:
        deleted = self.repo.delete(person_id)
        if deleted == 0:
            return {"error": "Person not found."}
        return {"status": 200, "message": "Person deleted successfully."}

    def find_by_name(self, name: str) -> Dict:
        doc = self.repo.find_by_name(name)
        if doc:
            return {"status": 200, "data": doc}
        return {"status": 204, "message": "Person not found"}
