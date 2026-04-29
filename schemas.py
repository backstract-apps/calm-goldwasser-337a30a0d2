from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Doctors(BaseModel):
    name: Optional[str]=None
    specialty: Optional[str]=None
    qualifications: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadDoctors(BaseModel):
    name: Optional[str]=None
    specialty: Optional[str]=None
    qualifications: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    short_description: Optional[str]=None
    slug: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    short_description: Optional[str]=None
    slug: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    patient_name: Optional[str]=None
    patient_phone: Optional[str]=None
    doctor_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    appointment_date_dt: Optional[Any]=None


class ReadAppointments(BaseModel):
    patient_name: Optional[str]=None
    patient_phone: Optional[str]=None
    doctor_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    appointment_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ContactMessages(BaseModel):
    sender_name: Optional[str]=None
    sender_phone: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadContactMessages(BaseModel):
    sender_name: Optional[str]=None
    sender_phone: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostServices(BaseModel):
    name: Optional[str]=None
    short_description: Optional[str]=None
    slug: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDoctors(BaseModel):
    name: Optional[str]=None
    specialty: Optional[str]=None
    qualifications: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDoctorsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    specialty: Optional[str]=None
    qualifications: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    patient_name: Optional[str]=None
    patient_phone: Optional[str]=None
    doctor_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    appointment_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostContactMessages(BaseModel):
    sender_name: Optional[str]=None
    sender_phone: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    sender_name: Optional[str]=None
    sender_phone: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    short_description: Optional[str]=None
    slug: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: Union[int, float] = Field(...)
    patient_name: Optional[str]=None
    patient_phone: Optional[str]=None
    doctor_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    appointment_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetServicesIdQueryParams(BaseModel):
    """Query parameter validation for get_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDoctorsIdQueryParams(BaseModel):
    """Query parameter validation for get_doctors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDoctorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_doctors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContactMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_contact_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_contact_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteServicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
