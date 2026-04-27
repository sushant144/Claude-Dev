from fastapi import FastAPI, Depends
from typing import Optional
from pydantic import BaseModel
from dependency_injector.wiring import inject, Provide
from container import Container
from contextlib import asynccontextmanager


# Create and configure container (wiring happens during lifespan startup)
container = Container()
container.config.from_dict({})


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup: wire container and seed DB (safe try/except)
    try:
        container.wire(modules=[__name__])
    except Exception as e:
        print(f"Warning: container wiring failed: {e}")

    try:
        repo = container.person_repository()
        SAMPLE_PERSONS = {
            1: {"name": "Sushant Rane", "age": 39, "city": "Mumbai"},
            2: {"name": "Anjali Bhosale", "age": 40, "city": "Pune"},
            3: {"name": "Rahul Deshmukh", "age": 35, "city": "Nagpur"},
            4: {"name": "Priya Sharma", "age": 28, "city": "Nashik"},
            5: {"name": "Amit Kumar", "age": 32, "city": "Aurangabad"},
            6: {"name": "Sneha Patil", "age": 27, "city": "Thane"},
            7: {"name": "Rohit Joshi", "age": 30, "city": "Solapur"},
            8: {"name": "Neha Deshpande", "age": 29, "city": "Kolhapur"},
            9: {"name": "Vikram Singh", "age": 33, "city": "Amravati"},
            10: {"name": "Pooja Mehta", "age": 31, "city": "Latur"},
        }
        try:
            repo.seed_if_empty(SAMPLE_PERSONS)
        except Exception as e:
            print(f"Warning: seeding persons collection failed: {e}")
    except Exception as e:
        print(f"Warning: startup seeding skipped: {e}")

    try:
        yield
    finally:
        try:
            container.shutdown_resources()
        except Exception as e:
            print(f"Warning: shutdown resources failed: {e}")
        try:
            container.unwire()
        except Exception:
            pass


app = FastAPI(lifespan=lifespan)


class Person(BaseModel):
    name: str
    age: int
    city: str


class PersonUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    city: Optional[str] = None



@app.get("/")
@inject
def index(service = Depends(Provide[Container.person_service])):
    return service.list_persons(limit=2)


@app.get("/person/{person_id}")
@inject
def get_person(person_id: int, service = Depends(Provide[Container.person_service])):
    return service.get_person(person_id)


@app.post("/person/{person_id}")
@inject
def create_person(person_id: int, person: Person, service = Depends(Provide[Container.person_service])):
    return service.create_person(person_id, person.model_dump())


@app.put("/person/{person_id}")
@inject
def update_person(person_id: int, person: Person, service = Depends(Provide[Container.person_service])):
    return service.update_person(person_id, person.model_dump())


@app.delete("/person/{person_id}")
@inject
def delete_person(person_id: int, service = Depends(Provide[Container.person_service])):
    return service.delete_person(person_id)


@app.get("/get-person-byname")
@inject
def get_person_by_name(*, name: Optional[str] = None, service = Depends(Provide[Container.person_service])):
    if name is None:
        return {"status": 204, "message": "Person not found"}
    return service.find_by_name(name)


@app.get("/health")
def health():
    """Health endpoint — checks MongoDB connectivity via the container mongo_client provider."""
    try:
        # container.mongo_client is a provider returning a MongoClient
        client = container.mongo_client()
        client.admin.command("ping")
        return {"status": "ok", "db": "ok"}
    except Exception as e:
        return {"status": "degraded", "db": str(e)}