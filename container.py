from dependency_injector import containers, providers
import mongo_client
from repository.person_repository import PersonRepository
from services.person_service import PersonService


class Container(containers.DeclarativeContainer):
    """Dependency injection container."""

    config = providers.Configuration()

    mongo_client = providers.Singleton(mongo_client.get_client)

    person_repository = providers.Factory(PersonRepository, client=mongo_client)

    person_service = providers.Factory(PersonService, repository=person_repository)
