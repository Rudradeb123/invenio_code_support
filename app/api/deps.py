from fastapi import Request
from app.core.tenant_manager import db_manager
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, text
from app.core.config import settings
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from app.utils.jwt_handler import verify_token
from alembic.config import Config
from alembic import command
import subprocess

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_tenant_session(token: str = Depends(oauth2_scheme)):
    db = None
    try:
        payload = verify_token(token)
        engine = db_manager.get_engine(payload["organization_id"])
        SessionLocal = sessionmaker(
            bind=engine, autoflush=False, autocommit=False)
        db = SessionLocal()
        yield db
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    finally:
        if db:
            db.close()


def get_db_session(request: Request):
    master_engine = create_engine(
        settings.MASTER_DATABASE_URL, pool_pre_ping=True)
    SessionLocal = sessionmaker(
        bind=master_engine, autoflush=False, autocommit=False)
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_database(db_name):
    engine = create_engine(settings.MASTER_DATABASE_URL)

    with engine.connect() as conn:
        conn.execution_options(isolation_level="AUTOCOMMIT")
        conn.execute(text(f"CREATE DATABASE {db_name};"))

def url_for(db_name):
    return f'postgresql://postgres:Eimpnmp%%402000@localhost:5432/{db_name}'

def run_migrations_alembic(db_name):
    # alembic_cfg = Config("alembic.ini")
    # alembic_cfg.set_main_option("sqlalchemy.url", url_for(db_name))
    # command.upgrade(alembic_cfg, "head", sql=False)
    cmd = [
        "alembic",
        "-x", f"db_url={url_for(db_name=db_name)}",
        "upgrade", "head"
    ]
    subprocess.run(cmd, check=True)
