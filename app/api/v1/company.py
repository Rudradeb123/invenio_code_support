from fastapi import APIRouter, Depends, HTTPException
from app.api.deps import get_tenant_session
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
from app.db.models.auth import User

from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import Company, Address, TaxInfo, StatusEnum
from schemas import (
    CompanyCreate, CompanyUpdate, CompanyResponse,
    AddressCreate, AddressUpdate, AddressResponse,
    TaxInfoCreate, TaxInfoUpdate, TaxInfoResponse
)
from services import (
    create_company, update_company, delete_company,
    get_company, get_companies_by_user,
    create_address, update_address, create_taxinfo, update_taxinfo
)

# router = APIRouter()

router = APIRouter()

# @router.get("/")
# def create_company(db: Session = Depends(get_tenant_session)):
#     try:
#         db_users = db.query(User).all()
#         print(db_users)
#         return {"message": "Company created successfully"}
#     except OperationalError as error:
#         raise HTTPException(status_code=500, detail=error._message())




@router.get("/check-db")
def check_tenant_db(db: Session = Depends(get_tenant_session)):
    try:
        users = db.query(User).all()
        return {"users": users}
    except OperationalError as error:
        raise HTTPException(status_code=500, detail=str(error))


# -------------------------------
# Create all tables
# -------------------------------
# Base.metadata.create_all(bind=engine)

# -------------------------------
# Initialize FastAPI app
# -------------------------------
# app = FastAPI(
#     title="ERP Data Management API",
#     description="API for managing company, address, and tax info",
#     version="1.0.0"
# )

# -------------------------------
# Company Router
# # -------------------------------
# router = APIRouter(
#     prefix="/api/v1/datamanagement/company",
#     tags=["Company"]
# )

@router.post("/", response_model=CompanyResponse)
def create_company_route(data: CompanyCreate, db: Session = Depends(get_db)):
    return create_company(db, data)

@router.put("/{company_id}", response_model=CompanyResponse)
def update_company_route(company_id: int, data: CompanyUpdate, db: Session = Depends(get_db)):
    company = update_company(db, company_id, data)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company

@router.get("/user/{user_id}", response_model=list[CompanyResponse])
def get_companies_for_user(user_id: int, db: Session = Depends(get_db)):
    return get_companies_by_user(db, user_id)

@router.get("/{company_id}", response_model=CompanyResponse)
def get_single_company(company_id: int, db: Session = Depends(get_db)):
    company = get_company(db, company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company

@router.delete("/{company_id}")
def delete_company_route(company_id: int, db: Session = Depends(get_db)):
    success = delete_company(db, company_id)
    if not success:
        raise HTTPException(status_code=404, detail="Company not found")
    return {"message": "Company deleted successfully"}

# Include the router
# app.include_router(router)

# -------------------------------
# Root endpoint
# # -------------------------------
# @app.get("/")
# def root():
#     return {"message": "Welcome to ERP Data Management API"}


    
    
