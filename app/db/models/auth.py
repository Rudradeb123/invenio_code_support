from sqlalchemy import Column, Integer, String, Boolean, DateTime, func, ForeignKey
from app.db.base_class import Base

class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "public"}

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    password = Column(String, nullable=False)
    is_owner = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class TenantDB(Base):
    __tablename__ = "tenant_db"
    __table_args__ = {"schema": "public"}

    id = Column(Integer, primary_key=True, index=True)
    organization_id = Column(Integer, ForeignKey("public.organization.id"))
    db_host = Column(String, nullable=False)
    db_name = Column(String, nullable=False)
    db_user = Column(String, nullable=False)
    db_password = Column(String, nullable=False)

class Organizations(Base):
    __tablename__ = "organization"
    __table_args__ = {"schema": "public"}

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("public.users.id"))
    name = Column(String, nullable=False)