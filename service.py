from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_loan_applications(db: Session):

    query = db.query(models.LoanApplications)

    loan_applications_all = query.all()
    loan_applications_all = (
        [new_data.to_dict() for new_data in loan_applications_all]
        if loan_applications_all
        else loan_applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_all": loan_applications_all},
    }
    return res


async def get_loan_applications_loan_id(db: Session, loan_id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))

    loan_applications_one = query.first()

    loan_applications_one = (
        (
            loan_applications_one.to_dict()
            if hasattr(loan_applications_one, "to_dict")
            else vars(loan_applications_one)
        )
        if loan_applications_one
        else loan_applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_one": loan_applications_one},
    }
    return res


async def get_users_details(db: Session):

    query = db.query(models.UsersDetails)

    users_details_all = query.all()
    users_details_all = (
        [new_data.to_dict() for new_data in users_details_all]
        if users_details_all
        else users_details_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_details_all": users_details_all},
    }
    return res


async def get_users_details_id(db: Session, id: int):

    query = db.query(models.UsersDetails)
    query = query.filter(and_(models.UsersDetails.id == id))

    users_details_one = query.first()

    users_details_one = (
        (
            users_details_one.to_dict()
            if hasattr(users_details_one, "to_dict")
            else vars(users_details_one)
        )
        if users_details_one
        else users_details_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_details_one": users_details_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_loan_applications_loan_id(
    db: Session, raw_data: schemas.PutLoanApplicationsLoanId
):
    loan_id: int = raw_data.loan_id
    user_id: int = raw_data.user_id
    loan_amount: str = raw_data.loan_amount
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))
    loan_applications_edited_record = query.first()

    if loan_applications_edited_record:
        for key, value in {
            "status": status,
            "loan_id": loan_id,
            "user_id": user_id,
            "created_at": created_at,
            "loan_amount": loan_amount,
        }.items():
            setattr(loan_applications_edited_record, key, value)

        db.commit()

        db.refresh(loan_applications_edited_record)

        loan_applications_edited_record = (
            loan_applications_edited_record.to_dict()
            if hasattr(loan_applications_edited_record, "to_dict")
            else vars(loan_applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_edited_record": loan_applications_edited_record},
    }
    return res


async def put_users_details_id(db: Session, raw_data: schemas.PutUsersDetailsId):
    id: int = raw_data.id
    address: str = raw_data.address
    pincode: str = raw_data.pincode

    query = db.query(models.UsersDetails)
    query = query.filter(and_(models.UsersDetails.id == id))
    users_details_edited_record = query.first()

    if users_details_edited_record:
        for key, value in {"id": id, "address": address, "pincode": pincode}.items():
            setattr(users_details_edited_record, key, value)

        db.commit()

        db.refresh(users_details_edited_record)

        users_details_edited_record = (
            users_details_edited_record.to_dict()
            if hasattr(users_details_edited_record, "to_dict")
            else vars(users_details_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_details_edited_record": users_details_edited_record},
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    email: str = raw_data.email
    phone: str = raw_data.phone
    created_at: datetime.datetime = raw_data.created_at
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "name": name,
            "email": email,
            "phone": phone,
            "user_id": user_id,
            "password": password,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users_details(db: Session, raw_data: schemas.PostUsersDetails):
    address: str = raw_data.address
    pincode: str = raw_data.pincode

    record_to_be_added = {"address": address, "pincode": pincode}
    new_users_details = models.UsersDetails(**record_to_be_added)
    db.add(new_users_details)
    db.commit()
    db.refresh(new_users_details)
    users_details_inserted_record = new_users_details.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_details_inserted_record": users_details_inserted_record},
    }
    return res


async def post_loan_applications(db: Session, raw_data: schemas.PostLoanApplications):
    user_id: int = raw_data.user_id
    loan_amount: str = raw_data.loan_amount
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "created_at": created_at,
        "loan_amount": loan_amount,
    }
    new_loan_applications = models.LoanApplications(**record_to_be_added)
    db.add(new_loan_applications)
    db.commit()
    db.refresh(new_loan_applications)
    loan_applications_inserted_record = new_loan_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "loan_applications_inserted_record": loan_applications_inserted_record
        },
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def delete_users_details_id(db: Session, id: int):

    query = db.query(models.UsersDetails)
    query = query.filter(and_(models.UsersDetails.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_details_deleted = record_to_delete.to_dict()
    else:
        users_details_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_details_deleted": users_details_deleted},
    }
    return res


async def delete_loan_applications_loan_id(db: Session, loan_id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.loan_id == loan_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_applications_deleted = record_to_delete.to_dict()
    else:
        loan_applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_deleted": loan_applications_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name
    email: str = raw_data.email
    phone: str = raw_data.phone
    created_at: str = convert_to_datetime(raw_data.created_at)
    password: str = raw_data.password

    record_to_be_added = {
        "name": name,
        "email": email,
        "phone": phone,
        "password": password,
        "created_at": created_at,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    import datetime
    import jwt

    secret_key = """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"""
    bs_jwt_payload = {
        "exp": int(
            (
                datetime.datetime.utcnow() + datetime.timedelta(seconds=100000)
            ).timestamp()
        ),
        "data": users_inserted_record,
    }

    token = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"token": token, "users_inserted_record": users_inserted_record},
    }
    return res
