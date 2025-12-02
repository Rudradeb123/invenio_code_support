from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.auth import UserLogin, UserBaseRead, OrganizationCreate
from app.db.models.auth import User, TenantDB, Organizations
from app.api.deps import get_db_session, create_database, run_migrations_alembic
from app.utils.password_helper import hash_password, verify_password
from app.utils.jwt_handler import create_access_token
from app.utils.helper import to_snake
from app.core.config import settings

router = APIRouter()


@router.post("/organization/register", response_model=UserBaseRead)
def admin_signup_api(organization: OrganizationCreate, db: Session = Depends(get_db_session)):
    user = organization.user
    existing_user = db.query(User).filter(User.email == user.email).first()

    # Create a Database
    create_database(to_snake(organization.name))
    run_migrations_alembic(to_snake(organization.name))
    return

    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    # Create the new User
    new_user = User(
        email=user.email,
        full_name=user.full_name,
        phone=user.phone,
        password=hash_password(user.password)
    )
    db.add(new_user)
    db.flush()

    # Create New Organization
    new_organization = Organizations(
        user_id=new_user.id,
        name=organization.name
    )
    db.add(new_organization)
    db.flush()

    # Create Tenant DB Credentials
    tenant = TenantDB(
        organization_id=new_organization.id,
        db_host=settings.DB_HOST,
        db_name=to_snake(organization.name),
        db_user=settings.DB_USER,
        db_password=settings.DB_PASSWORD
    )
    db.add(tenant)

    

    db.commit()
    db.refresh(new_user)
    db.refresh(tenant)
    db.refresh(new_organization)

    return new_user


@router.post("/login")
def admin_login_api(user: UserLogin, db: Session = Depends(get_db_session)):
    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Get Organization Details
    db_organization = db.query(Organizations).filter(
        Organizations.user_id == db_user.id).first()

    if not db_organization:
        raise HTTPException(status_code=401, detail="No Organization Found")

    access_token = create_access_token(
        {"user_id": db_user.id, 'organization_id': db_organization.id})

    return {
        "access_token": access_token,
        "token_type": "Bearer",
        "user": db_user
    }
