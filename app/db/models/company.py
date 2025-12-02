from sqlalchemy import Column, Integer, String, Enum as SqlEnum, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from enum import Enum


# -------------------- ENUMS --------------------

class StatusEnum(str, Enum):
    Active = "Active"
    Inactive = "Inactive"


class TaxTypeEnum(str, Enum):
    Individual = "Individual"
    PartnershipFirm = "Partnership Firm"
    PrivateLimited = "Private Limited Company"
    LLP = "Limited Liability Partnership"
    HUF = "HUF"


# -------------------- MODELS --------------------

class Address(Base):
    __tablename__ = "address"

    id = Column(Integer, primary_key=True, index=True)
    address_line1 = Column(String, nullable=False)
    address_line2 = Column(String, nullable=True)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    country = Column(String, nullable=False)
    postal_code = Column(String, nullable=False)
    landmark = Column(String, nullable=True)

    # Reverse relationship for Company
    company = relationship("Company", back_populates="address", uselist=False)


class TaxInfo(Base):
    __tablename__ = "taxinfo"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(SqlEnum(TaxTypeEnum), nullable=False)
    gstin = Column(String, nullable=False)
    pan = Column(String, nullable=False)
    cin_llpin = Column(String, nullable=True)

    # Reverse relationship for Company
    company = relationship("Company", back_populates="taxinfo", uselist=False)


class Company(Base):
    __tablename__ = "company"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)

    brand_name = Column(String, nullable=False)
    legal_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    mobile = Column(String, nullable=True)
    telephone = Column(String, nullable=True)
    fax = Column(String, nullable=True)

    status = Column(SqlEnum(StatusEnum), nullable=False)

    address_id = Column(Integer, ForeignKey("address.id"))
    taxinfo_id = Column(Integer, ForeignKey("taxinfo.id"))

    # Relationships
    address = relationship("Address", back_populates="company")
    taxinfo = relationship("TaxInfo", back_populates="company")
