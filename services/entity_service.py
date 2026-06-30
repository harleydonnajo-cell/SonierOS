from repositories.entity_repository import EntityRepository


class EntityService:
    VALID_ENTITY_TYPES = [
        "Individual",
        "Trust",
        "Estate",
        "LLC",
        "Corporation",
        "Ministry",
        "Nonprofit",
        "Partnership",
        "Bank",
        "Government",
        "Foreign Trust",
        "Other",
    ]

    VALID_STATUSES = ["Active", "Inactive", "Archived"]

    def __init__(self, database):
        self.database = database

    def list_entities(self, query="", status="All"):
        session = self.database.get_session()
        try:
            repository = EntityRepository(session)
            return repository.search(query=query, status=status)
        finally:
            session.close()

    def get_entity(self, entity_id):
        session = self.database.get_session()
        try:
            repository = EntityRepository(session)
            return repository.get_by_id(entity_id)
        finally:
            session.close()

    def count_entities(self):
        session = self.database.get_session()
        try:
            repository = EntityRepository(session)
            return repository.count()
        finally:
            session.close()

    def create_entity(self, name, entity_type, tax_id="", status="Active", notes=""):
        self._validate(name, entity_type, status)

        session = self.database.get_session()
        try:
            repository = EntityRepository(session)
            return repository.create(
                name=name.strip(),
                entity_type=entity_type,
                tax_id=tax_id.strip(),
                status=status,
                notes=notes.strip(),
            )
        finally:
            session.close()

    def update_entity(self, entity_id, name, entity_type, tax_id="", status="Active", notes=""):
        self._validate(name, entity_type, status)

        session = self.database.get_session()
        try:
            repository = EntityRepository(session)
            return repository.update(
                entity_id=entity_id,
                name=name.strip(),
                entity_type=entity_type,
                tax_id=tax_id.strip(),
                status=status,
                notes=notes.strip(),
            )
        finally:
            session.close()

    def delete_entity(self, entity_id):
        session = self.database.get_session()
        try:
            repository = EntityRepository(session)
            return repository.delete(entity_id)
        finally:
            session.close()

    def _validate(self, name, entity_type, status):
        if not name or not name.strip():
            raise ValueError("Entity name is required.")

        if entity_type not in self.VALID_ENTITY_TYPES:
            raise ValueError("Invalid entity type.")

        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid entity status.")