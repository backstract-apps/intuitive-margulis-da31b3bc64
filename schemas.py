from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    distance: Optional[float]=None
    duration_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadActivities(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    distance: Optional[float]=None
    duration_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Schedules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    day_of_week: Optional[Union[int, float]]=None
    target_distance: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadSchedules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    day_of_week: Optional[Union[int, float]]=None
    target_distance: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Milestones(BaseModel):
    user_id: Optional[Union[int, float]]=None
    hierarchy_level: Optional[Union[int, float]]=None
    title: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMilestones(BaseModel):
    user_id: Optional[Union[int, float]]=None
    hierarchy_level: Optional[Union[int, float]]=None
    title: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutSchedulesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    day_of_week: Optional[Union[int, float]]=None
    target_distance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMilestones(BaseModel):
    user_id: Optional[Union[int, float]]=None
    hierarchy_level: Optional[Union[int, float]]=None
    title: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    distance: Optional[Any]=None
    duration_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    distance: Optional[Any]=None
    duration_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSchedules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    day_of_week: Optional[Union[int, float]]=None
    target_distance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMilestonesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    hierarchy_level: Optional[Union[int, float]]=None
    title: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSchedulesIdQueryParams(BaseModel):
    """Query parameter validation for get_schedules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMilestonesIdQueryParams(BaseModel):
    """Query parameter validation for get_milestones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMilestonesIdQueryParams(BaseModel):
    """Query parameter validation for delete_milestones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSchedulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_schedules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
