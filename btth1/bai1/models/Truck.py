from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .Association import package_truck

class TruckModel(Base):
    __tablename__ = "trucks"

    id = Column(Integer, primary_key=True, index=True)
    license_plate = Column(String(50), nullable=False)

    packages = relationship("PackageModel", secondary=package_truck, back_populates="trucks")
