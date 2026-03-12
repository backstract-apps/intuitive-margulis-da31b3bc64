from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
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
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def delete_activities_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def get_schedules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Schedules)
    query = query.filter(and_(models.Schedules.id == id))

    schedules_one = query.first()

    schedules_one = (
        (
            schedules_one.to_dict()
            if hasattr(schedules_one, "to_dict")
            else vars(schedules_one)
        )
        if schedules_one
        else schedules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schedules_one": schedules_one},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def put_schedules_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSchedulesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    activity_type: str = raw_data.activity_type
    day_of_week: Union[int, float] = raw_data.day_of_week
    target_distance: float = raw_data.target_distance
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Schedules)
    query = query.filter(and_(models.Schedules.id == id))
    schedules_edited_record = query.first()

    if schedules_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "day_of_week": day_of_week,
            "activity_type": activity_type,
            "created_at_dt": created_at_dt,
            "target_distance": target_distance,
        }.items():
            setattr(schedules_edited_record, key, value)

        db.commit()

        # db.refresh(schedules_edited_record)

        schedules_edited_record = (
            schedules_edited_record.to_dict()
            if hasattr(schedules_edited_record, "to_dict")
            else vars(schedules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schedules_edited_record": schedules_edited_record},
    }
    return res


async def get_milestones(request: Request, db: Session):

    query = db.query(models.Milestones)

    milestones_all = query.all()
    milestones_all = (
        [new_data.to_dict() for new_data in milestones_all]
        if milestones_all
        else milestones_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_all": milestones_all},
    }
    return res


async def get_milestones_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))

    milestones_one = query.first()

    milestones_one = (
        (
            milestones_one.to_dict()
            if hasattr(milestones_one, "to_dict")
            else vars(milestones_one)
        )
        if milestones_one
        else milestones_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_one": milestones_one},
    }
    return res


async def post_milestones(
    request: Request,
    db: Session,
    raw_data: schemas.PostMilestones,
):
    user_id: Union[int, float] = raw_data.user_id
    hierarchy_level: Union[int, float] = raw_data.hierarchy_level
    title: str = raw_data.title
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "hierarchy_level": hierarchy_level,
    }
    new_milestones = models.Milestones(**record_to_be_added)
    db.add(new_milestones)
    db.commit()
    # db.refresh(new_milestones)
    milestones_inserted_record = new_milestones.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_inserted_record": milestones_inserted_record},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_activities(request: Request, db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def get_schedules(request: Request, db: Session):

    query = db.query(models.Schedules)

    schedules_all = query.all()
    schedules_all = (
        [new_data.to_dict() for new_data in schedules_all]
        if schedules_all
        else schedules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schedules_all": schedules_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def get_activities_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def post_activities(
    request: Request,
    db: Session,
    raw_data: schemas.PostActivities,
):
    user_id: Union[int, float] = raw_data.user_id
    activity_type: str = raw_data.activity_type
    distance: float = raw_data.distance
    duration_minutes: Union[int, float] = raw_data.duration_minutes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "distance": distance,
        "activity_type": activity_type,
        "created_at_dt": created_at_dt,
        "duration_minutes": duration_minutes,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    # db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_activities_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutActivitiesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    activity_type: str = raw_data.activity_type
    distance: float = raw_data.distance
    duration_minutes: Union[int, float] = raw_data.duration_minutes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "distance": distance,
            "activity_type": activity_type,
            "created_at_dt": created_at_dt,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()

        # db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def post_schedules(
    request: Request,
    db: Session,
    raw_data: schemas.PostSchedules,
):
    user_id: Union[int, float] = raw_data.user_id
    activity_type: str = raw_data.activity_type
    day_of_week: Union[int, float] = raw_data.day_of_week
    target_distance: float = raw_data.target_distance
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "day_of_week": day_of_week,
        "activity_type": activity_type,
        "created_at_dt": created_at_dt,
        "target_distance": target_distance,
    }
    new_schedules = models.Schedules(**record_to_be_added)
    db.add(new_schedules)
    db.commit()
    # db.refresh(new_schedules)
    schedules_inserted_record = new_schedules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schedules_inserted_record": schedules_inserted_record},
    }
    return res


async def put_milestones_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMilestonesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    hierarchy_level: Union[int, float] = raw_data.hierarchy_level
    title: str = raw_data.title
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))
    milestones_edited_record = query.first()

    if milestones_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "hierarchy_level": hierarchy_level,
        }.items():
            setattr(milestones_edited_record, key, value)

        db.commit()

        # db.refresh(milestones_edited_record)

        milestones_edited_record = (
            milestones_edited_record.to_dict()
            if hasattr(milestones_edited_record, "to_dict")
            else vars(milestones_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_edited_record": milestones_edited_record},
    }
    return res


async def delete_milestones_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        milestones_deleted = record_to_delete.to_dict()
    else:
        milestones_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_deleted": milestones_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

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


async def delete_schedules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Schedules)
    query = query.filter(and_(models.Schedules.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        schedules_deleted = record_to_delete.to_dict()
    else:
        schedules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schedules_deleted": schedules_deleted},
    }
    return res
