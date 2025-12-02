from sqlalchemy.orm import Session
from models import Company, Address, TaxInfo
from schemas import CompanyCreate, CompanyUpdate, AddressCreate, TaxInfoCreate


# =====================================================
# Address CRUD
# =====================================================

def create_address(db: Session, data: AddressCreate):
    obj = Address(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update_address(db: Session, db_obj: Address, data):
    for field, value in data.dict(exclude_unset=True).items():
        setattr(db_obj, field, value)
    db.commit()
    db.refresh(db_obj)
    return db_obj


# =====================================================
# Tax Info CRUD
# =====================================================

def create_taxinfo(db: Session, data: TaxInfoCreate):
    obj = TaxInfo(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update_taxinfo(db: Session, db_obj: TaxInfo, data):
    for field, value in data.dict(exclude_unset=True).items():
        setattr(db_obj, field, value)
    db.commit()
    db.refresh(db_obj)
    return db_obj


# =====================================================
# Company CRUD
# =====================================================

def create_company(db: Session, data: CompanyCreate):

    address_obj = create_address(db, data.address) if data.address else None
    taxinfo_obj = create_taxinfo(db, data.taxinfo) if data.taxinfo else None

    company = Company(
        user_id=data.user_id,
        brand_name=data.brand_name,
        legal_name=data.legal_name,
        email=data.email,
        mobile=data.mobile,
        telephone=data.telephone,
        fax=data.fax,
        status=data.status,
        address_id=address_obj.id if address_obj else None,
        taxinfo_id=taxinfo_obj.id if taxinfo_obj else None
    )

    db.add(company)
    db.commit()
    db.refresh(company)
    return company


def update_company(db: Session, company_id: int, data: CompanyUpdate):

    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        return None

    # Update base fields
    for field, value in data.dict(exclude_unset=True, exclude={"address", "taxinfo"}).items():
        setattr(company, field, value)

    # --- Address ---
    if data.address:
        if company.address:
            update_address(db, company.address, data.address)
        else:
            new_address = create_address(db, data.address)
            company.address_id = new_address.id

    # --- Tax Info ---
    if data.taxinfo:
        if company.taxinfo:
            update_taxinfo(db, company.taxinfo, data.taxinfo)
        else:
            new_tax = create_taxinfo(db, data.taxinfo)
            company.taxinfo_id = new_tax.id

    db.commit()
    db.refresh(company)
    return company


def get_company(db: Session, company_id: int):
    return db.query(Company).filter(Company.id == company_id).first()


def get_companies_by_user(db: Session, user_id: int):
    return db.query(Company).filter(Company.user_id == user_id).all()


def delete_company(db: Session, company_id: int):
    obj = db.query(Company).filter(Company.id == company_id).first()
    if not obj:
        return False

    db.delete(obj)
    db.commit()
    return True
