from sqlalchemy import or_

from models.entity import Entity


class EntityRepository:
    def __init__(self, session):
        self.session = session

    def list_all(self):
        return self.session.query(Entity).order_by(Entity.name.asc()).all()

    def search(self, query="", status=None):
        records = self.session.query(Entity)

        if query:
            pattern = f"%{query}%"
            records = records.filter(
                or_(
                    Entity.name.ilike(pattern),
                    Entity.entity_type.ilike(pattern),
                    Entity.tax_id.ilike(pattern),
                    Entity.status.ilike(pattern),
                )
            )

        if status and status != "All":
            records = records.filter(Entity.status == status)

        return records.order_by(Entity.name.asc()).all()

    def get_by_id(self, entity_id):
        return self.session.query(Entity).filter(Entity.id == entity_id).first()

    def create(self, name, entity_type, tax_id="", status="Active", notes=""):
        entity = Entity(
            name=name,
            entity_type=entity_type,
            tax_id=tax_id,
            status=status,
            notes=notes,
        )
        self.session.add(entity)
        self.session.commit()
        self.session.refresh(entity)
        return entity

    def update(self, entity_id, name, entity_type, tax_id="", status="Active", notes=""):
        entity = self.get_by_id(entity_id)

        if not entity:
            return None

        entity.name = name
        entity.entity_type = entity_type
        entity.tax_id = tax_id
        entity.status = status
        entity.notes = notes

        self.session.commit()
        self.session.refresh(entity)
        return entity

    def delete(self, entity_id):
        entity = self.get_by_id(entity_id)

        if not entity:
            return False

        self.session.delete(entity)
        self.session.commit()
        return True

    def count(self):
        return self.session.query(Entity).count()