from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session, joinedload, selectinload
from sqlalchemy import func

from db import get_db
from models import Department, Doctor, Operation
from schemas import DepartmentCreate,DepartmentResponse,DepartmentDetail,DoctorResponse,DoctorCreate, DoctorDetail , OperationCreate, OperationResponse, OperationPage



import math


app = FastAPI()


@app.post('/departments/', response_model=DepartmentResponse)
def create_department(department : DepartmentCreate, db : Session = Depends(get_db)):

    department_old = db.query(Department).filter(Department.name == department.name).first()

    if department_old:
        raise HTTPException(400, 'Department already exists')

    department_new = Department(**department.model_dump())

    db.add(department_new)
    db.commit()
    db.refresh(department_new)

    return department_new


@app.get('/departments/', response_model=list[DepartmentResponse])
def get_departments(db : Session = Depends(get_db)):

    return db.query(Department).all()


@app.get('/departments/{id}', response_model=DepartmentDetail)
def get_department_by_id(id : int, db : Session = Depends(get_db)):

    department = db.query(Department).options(selectinload(Department.doctors)).filter(Department.id == id).first()

    if not department:
        raise HTTPException(404, 'Not found')

    return department



@app.put('/departments/{id}', response_model=DepartmentResponse)
def update_department(id : int, department : DepartmentCreate, db : Session = Depends(get_db)):

    department_old = db.query(Department).filter(Department.id == id).first()

    if not department_old:
        raise HTTPException(404, 'Not found')


    department_old.name = department.name
    department_old.floor = department.floor
    department_old.budget = department.budget

    db.commit()
    db.refresh(department_old)

    return department_old


@app.delete('/departments/{id}')
def delete_department(id : int, db : Session = Depends(get_db)):

    department = db.query(Department).filter(Department.id == id).first()

    if not department:
        raise HTTPException(404, 'Not found')


    db.delete(department)
    db.commit()

    return {"message": "Department deleted"}


@app.post('/doctors', response_model=DoctorResponse)
def create_doctors(doctors: DoctorCreate, db:Session = Depends(get_db)):

    doctor_new = Doctor(**doctors.model_dump())

    db.add(doctor_new)
    db.commit()
    db.refresh(doctor_new)

    return doctor_new



@app.get("/doctors", response_model=list[DoctorResponse])
def get_doctors(db:Session=Depends(get_db)):
    return db.query(Doctor).all()



@app.get('/doctors/{id}', response_model=DoctorDetail)
def get_doctors_by_id(id:int, db :Session = Depends(get_db)):
    
    doctor = db.query(Doctor).options(selectinload(Doctor.department)).filter(Doctor.id == id).first()
    
    if not doctor:
        raise HTTPException(404, 'Not found')
    
    return doctor



@app.put('/doctors/{id}', response_model=DoctorResponse)
def update_doctor(id: int, doctor : DoctorCreate, db: Session = Depends(get_db)):
    
    doctor_old = db.query(Doctor).filter(Doctor.id == id). first()
    
    if not doctor_old:
        raise HTTPException(404, 'Not found')
    
    doctor_old.full_name = doctor.full_name
    doctor_old.specialization = doctor.specialization
    doctor_old.salary = doctor.salary
    doctor_old.department_id = doctor.department_id
    
    db.commit()
    db.refresh(doctor_old)
    
    return doctor_old



@app.delete('/doctors/{id}')
def delete_doctors(id : int, db : Session = Depends(get_db)):

    doctor = db.query(Doctor).filter(Doctor.id == id).first()

    if not doctor:
        raise HTTPException(404, 'Not found')


    db.delete(doctor)
    db.commit()

    return {"message": "doctor deleted"}




