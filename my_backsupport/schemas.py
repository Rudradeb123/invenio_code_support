from pydantic import BaseModel, EmailStr
from typing import Optional
from models import StatusEnum, TaxTypeEnum


# ---------------------------------------------------
# Address Schemas
# ---------------------------------------------------

class AddressBase(BaseModel):
    address_line1: str
    address_line2: Optional[str] = None
    city: str
    state: str
    country: str
    postal_code: str
    landmark: Optional[str] = None


class AddressCreate(AddressBase):
    pass


class AddressUpdate(BaseModel):
    address_line1: Optional[str] = None
    address_line2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    postal_code: Optional[str] = None
    landmark: Optional[str] = None


class AddressResponse(AddressBase):
    id: int

    class Config:
        from_attributes = True


# ---------------------------------------------------
# Tax Info Schemas
# ---------------------------------------------------

class TaxInfoBase(BaseModel):
    type: TaxTypeEnum
    gstin: str
    pan: str
    cin_llpin: Optional[str] = None


class TaxInfoCreate(TaxInfoBase):
    pass


class TaxInfoUpdate(BaseModel):
    type: Optional[TaxTypeEnum] = None
    gstin: Optional[str] = None
    pan: Optional[str] = None
    cin_llpin: Optional[str] = None


class TaxInfoResponse(TaxInfoBase):
    id: int

    class Config:
        from_attributes = True


# ---------------------------------------------------
# Company Schemas
# ---------------------------------------------------

class CompanyBase(BaseModel):
    user_id: int
    brand_name: str
    legal_name: str
    email: EmailStr
    mobile: Optional[str] = None
    telephone: Optional[str] = None
    fax: Optional[str] = None
    status: StatusEnum


class CompanyCreate(CompanyBase):
    address: Optional[AddressCreate] = None
    taxinfo: Optional[TaxInfoCreate] = None


class CompanyUpdate(BaseModel):
    brand_name: Optional[str] = None
    legal_name: Optional[str] = None
    email: Optional[EmailStr] = None
    mobile: Optional[str] = None
    telephone: Optional[str] = None
    fax: Optional[str] = None
    status: Optional[StatusEnum] = None

    address: Optional[AddressUpdate] = None
    taxinfo: Optional[TaxInfoUpdate] = None


class CompanyResponse(CompanyBase):
    id: int
    address: Optional[AddressResponse] = None
    taxinfo: Optional[TaxInfoResponse] = None

    class Config:
        from_attributes   = True
