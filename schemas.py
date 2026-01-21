from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class LoanApplications(BaseModel):
    user_id: int
    loan_amount: Any
    status: Optional[Any]=None
    created_at: Optional[datetime.time]=None


class ReadLoanApplications(BaseModel):
    user_id: int
    loan_amount: Any
    status: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: str
    email: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None
    password: Optional[str]=None


class ReadUsers(BaseModel):
    name: str
    email: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class UsersDetails(BaseModel):
    address: Optional[str]=None
    pincode: Optional[str]=None


class ReadUsersDetails(BaseModel):
    address: Optional[str]=None
    pincode: Optional[str]=None
    class Config:
        from_attributes = True




class PutLoanApplicationsLoanId(BaseModel):
    loan_id: Optional[int]=None
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersDetailsId(BaseModel):
    id: Optional[int]=None
    address: Optional[str]=None
    pincode: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsersDetails(BaseModel):
    address: Optional[str]=None
    pincode: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetLoanApplicationsLoanIdQueryParams(BaseModel):
    """Query parameter validation for get_loan_applications_loan_id"""
    loan_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersDetailsIdQueryParams(BaseModel):
    """Query parameter validation for get_users_details_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUsersDetailsIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_details_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLoanApplicationsLoanIdQueryParams(BaseModel):
    """Query parameter validation for delete_loan_applications_loan_id"""
    loan_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
