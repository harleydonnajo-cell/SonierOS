from core.database import DatabaseManager
from services.entity_service import EntityService


def test_entity_crud_cycle():
    database = DatabaseManager()
    database.initialize()

    service = EntityService(database)

    entity = service.create_entity(
        name="CRUD Test Entity",
        entity_type="Trust",
        tax_id="12-3456789",
        status="Active",
        notes="Created during test.",
    )

    assert entity.name == "CRUD Test Entity"

    updated = service.update_entity(
        entity_id=entity.id,
        name="Updated CRUD Test Entity",
        entity_type="Trust",
        tax_id="12-3456789",
        status="Inactive",
        notes="Updated during test.",
    )

    assert updated.name == "Updated CRUD Test Entity"
    assert updated.status == "Inactive"

    found = service.list_entities(query="Updated CRUD")
    assert len(found) >= 1

    deleted = service.delete_entity(entity.id)
    assert deleted is True
