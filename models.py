from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, func
from sqlalchemy.orm import relationship
from db import Base


class Department(Base):
    __tablename__ = 'departments'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    floor = Column(Integer)
    budget = Column(Float)

    doctors = relationship("Doctor", back_populates="department")
    
class Doctor(Base):
    __tablename__ = 'doctors'

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    specialization = Column(String(100), nullable=False)
    salary = Column(Float, nullable=False)

    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    department = relationship("Department", back_populates="doctors")
    operations = relationship("Operation", back_populates="doctor")
    

class Operation(Base):
    __tablename__ = 'operations'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    operation_date = Column(Date, nullable=False)
    cost = Column(Float, nullable=False)
    description = Column(String(255))
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)

    doctor = relationship("Doctor", back_populates="operations")








