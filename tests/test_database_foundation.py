from core.database import DatabaseManager
from services.entity_service import EntityService


def test_database_initializes():
    database = DatabaseManager()
    assert database.initialize() is True


def test_entity_service_creates_entity():
    database = DatabaseManager()
    database.initialize()
    service = EntityService(database)
    entity = service.create_entity(
        name="Test Entity", entity_type="Individual", tax_id="",
        status="Active", notes="Created by automated test."
    )
    assert entity.name == "Test Entity"
    assert entity.entity_type == "Individual"
