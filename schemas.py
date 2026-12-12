from pydantic import BaseModel, Field, field_validator
from datetime import date

class DepartmentCreate(BaseModel):

    name : str
    floor : int = Field(ge=1)
    budget : float = Field(ge=0)

class DoctorCreate(BaseModel):

    full_name : str = Field(min_length=3, max_length=100)
    specialization : str
    salary : float = Field(gt=0)
    department_id : int


class OperationCreate(BaseModel):
    name : str 
    operation_date : date
    cost : float
    descriptions : str | None = None
    
class DepartmentResponse(DepartmentCreate):

    id : int

    class Config:
        from_attributes = True


class DoctorResponse(DoctorCreate):

    id : int
    department : DepartmentResponse

    class Config:
        from_attributes = True



class DoctorResponse2(DoctorCreate):

    id : int

    class Config:
        from_attributes = True




class DepartmentDetail(DepartmentResponse):

    doctors : list[DoctorResponse2]




class OperationResponse(OperationCreate):

    id : int
    doctor : DoctorResponse

    class Config:
        from_attributes = True




class OperationPage(BaseModel):

    total : int
    page : int
    size : int
    pages : int
    results : list[OperationResponse]




class DoctorDetail(DoctorResponse):

    operations_count : int
    total_cost : float

