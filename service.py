from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_funnel_events_id(db: Session, id: int):

    query = db.query(models.FunnelEvents)
    query = query.filter(and_(models.FunnelEvents.id == id))

    funnel_events_one = query.first()

    funnel_events_one = (
        (
            funnel_events_one.to_dict()
            if hasattr(funnel_events_one, "to_dict")
            else vars(funnel_events_one)
        )
        if funnel_events_one
        else funnel_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_events_one": funnel_events_one},
    }
    return res


async def get_campaign_segments(db: Session):

    query = db.query(models.CampaignSegments)

    campaign_segments_all = query.all()
    campaign_segments_all = (
        [new_data.to_dict() for new_data in campaign_segments_all]
        if campaign_segments_all
        else campaign_segments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaign_segments_all": campaign_segments_all},
    }
    return res


async def post_funnel_events(db: Session, raw_data: schemas.PostFunnelEvents):
    campaign_segment_id: int = raw_data.campaign_segment_id
    funnel_stage_id: int = raw_data.funnel_stage_id
    external_user_identifier: str = raw_data.external_user_identifier
    event_timestamp: str = raw_data.event_timestamp
    event_type: str = raw_data.event_type
    source_url: str = raw_data.source_url
    target_cta_clicked: str = raw_data.target_cta_clicked
    is_conversion_event: int = raw_data.is_conversion_event
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "created_at": created_at,
        "event_type": event_type,
        "source_url": source_url,
        "event_timestamp": event_timestamp,
        "funnel_stage_id": funnel_stage_id,
        "target_cta_clicked": target_cta_clicked,
        "campaign_segment_id": campaign_segment_id,
        "is_conversion_event": is_conversion_event,
        "external_user_identifier": external_user_identifier,
    }
    new_funnel_events = models.FunnelEvents(**record_to_be_added)
    db.add(new_funnel_events)
    db.commit()
    db.refresh(new_funnel_events)
    funnel_events_inserted_record = new_funnel_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_events_inserted_record": funnel_events_inserted_record},
    }
    return res


async def put_funnel_events_id(db: Session, raw_data: schemas.PutFunnelEventsId):
    id: int = raw_data.id
    campaign_segment_id: int = raw_data.campaign_segment_id
    funnel_stage_id: int = raw_data.funnel_stage_id
    external_user_identifier: str = raw_data.external_user_identifier
    event_timestamp: str = raw_data.event_timestamp
    event_type: str = raw_data.event_type
    source_url: str = raw_data.source_url
    target_cta_clicked: str = raw_data.target_cta_clicked
    is_conversion_event: int = raw_data.is_conversion_event
    created_at: str = raw_data.created_at

    query = db.query(models.FunnelEvents)
    query = query.filter(and_(models.FunnelEvents.id == id))
    funnel_events_edited_record = query.first()

    if funnel_events_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "event_type": event_type,
            "source_url": source_url,
            "event_timestamp": event_timestamp,
            "funnel_stage_id": funnel_stage_id,
            "target_cta_clicked": target_cta_clicked,
            "campaign_segment_id": campaign_segment_id,
            "is_conversion_event": is_conversion_event,
            "external_user_identifier": external_user_identifier,
        }.items():
            setattr(funnel_events_edited_record, key, value)

        db.commit()
        db.refresh(funnel_events_edited_record)

        funnel_events_edited_record = (
            funnel_events_edited_record.to_dict()
            if hasattr(funnel_events_edited_record, "to_dict")
            else vars(funnel_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_events_edited_record": funnel_events_edited_record},
    }
    return res


async def delete_funnel_events_id(db: Session, id: int):

    query = db.query(models.FunnelEvents)
    query = query.filter(and_(models.FunnelEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        funnel_events_deleted = record_to_delete.to_dict()
    else:
        funnel_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_events_deleted": funnel_events_deleted},
    }
    return res


async def get_campaigns(db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
    }
    return res


async def post_responses(db: Session, raw_data: schemas.PostResponses):
    campaign_segment_id: int = raw_data.campaign_segment_id
    external_user_identifier: str = raw_data.external_user_identifier
    response_type: str = raw_data.response_type
    response_timestamp: str = raw_data.response_timestamp
    details_json: str = raw_data.details_json
    is_conversion: int = raw_data.is_conversion
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "created_at": created_at,
        "details_json": details_json,
        "is_conversion": is_conversion,
        "response_type": response_type,
        "response_timestamp": response_timestamp,
        "campaign_segment_id": campaign_segment_id,
        "external_user_identifier": external_user_identifier,
    }
    new_responses = models.Responses(**record_to_be_added)
    db.add(new_responses)
    db.commit()
    db.refresh(new_responses)
    responses_inserted_record = new_responses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"responses_inserted_record": responses_inserted_record},
    }
    return res


async def put_responses_id(db: Session, raw_data: schemas.PutResponsesId):
    id: int = raw_data.id
    campaign_segment_id: int = raw_data.campaign_segment_id
    external_user_identifier: str = raw_data.external_user_identifier
    response_type: str = raw_data.response_type
    response_timestamp: str = raw_data.response_timestamp
    details_json: str = raw_data.details_json
    is_conversion: int = raw_data.is_conversion
    created_at: str = raw_data.created_at

    query = db.query(models.Responses)
    query = query.filter(and_(models.Responses.id == id))
    responses_edited_record = query.first()

    if responses_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "details_json": details_json,
            "is_conversion": is_conversion,
            "response_type": response_type,
            "response_timestamp": response_timestamp,
            "campaign_segment_id": campaign_segment_id,
            "external_user_identifier": external_user_identifier,
        }.items():
            setattr(responses_edited_record, key, value)

        db.commit()
        db.refresh(responses_edited_record)

        responses_edited_record = (
            responses_edited_record.to_dict()
            if hasattr(responses_edited_record, "to_dict")
            else vars(responses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"responses_edited_record": responses_edited_record},
    }
    return res


async def delete_responses_id(db: Session, id: int):

    query = db.query(models.Responses)
    query = query.filter(and_(models.Responses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        responses_deleted = record_to_delete.to_dict()
    else:
        responses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"responses_deleted": responses_deleted},
    }
    return res


async def post_target_bases(db: Session, raw_data: schemas.PostTargetBases):
    created_by: int = raw_data.created_by
    name: str = raw_data.name
    description: str = raw_data.description
    source_system: str = raw_data.source_system
    total_records: int = raw_data.total_records
    last_refreshed_at: str = raw_data.last_refreshed_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "created_by": created_by,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "description": description,
        "source_system": source_system,
        "total_records": total_records,
        "last_refreshed_at": last_refreshed_at,
    }
    new_target_bases = models.TargetBases(**record_to_be_added)
    db.add(new_target_bases)
    db.commit()
    db.refresh(new_target_bases)
    target_bases_inserted_record = new_target_bases.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"target_bases_inserted_record": target_bases_inserted_record},
    }
    return res


async def put_funnels_id(db: Session, raw_data: schemas.PutFunnelsId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    is_default: int = raw_data.is_default
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Funnels)
    query = query.filter(and_(models.Funnels.id == id))
    funnels_edited_record = query.first()

    if funnels_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "is_default": is_default,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(funnels_edited_record, key, value)

        db.commit()
        db.refresh(funnels_edited_record)

        funnels_edited_record = (
            funnels_edited_record.to_dict()
            if hasattr(funnels_edited_record, "to_dict")
            else vars(funnels_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnels_edited_record": funnels_edited_record},
    }
    return res


async def put_target_bases_id(db: Session, raw_data: schemas.PutTargetBasesId):
    id: int = raw_data.id
    created_by: int = raw_data.created_by
    name: str = raw_data.name
    description: str = raw_data.description
    source_system: str = raw_data.source_system
    total_records: int = raw_data.total_records
    last_refreshed_at: str = raw_data.last_refreshed_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.TargetBases)
    query = query.filter(and_(models.TargetBases.id == id))
    target_bases_edited_record = query.first()

    if target_bases_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "created_by": created_by,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "description": description,
            "source_system": source_system,
            "total_records": total_records,
            "last_refreshed_at": last_refreshed_at,
        }.items():
            setattr(target_bases_edited_record, key, value)

        db.commit()
        db.refresh(target_bases_edited_record)

        target_bases_edited_record = (
            target_bases_edited_record.to_dict()
            if hasattr(target_bases_edited_record, "to_dict")
            else vars(target_bases_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"target_bases_edited_record": target_bases_edited_record},
    }
    return res


async def delete_funnels_id(db: Session, id: int):

    query = db.query(models.Funnels)
    query = query.filter(and_(models.Funnels.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        funnels_deleted = record_to_delete.to_dict()
    else:
        funnels_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnels_deleted": funnels_deleted},
    }
    return res


async def get_funnel_events(db: Session):

    query = db.query(models.FunnelEvents)

    funnel_events_all = query.all()
    funnel_events_all = (
        [new_data.to_dict() for new_data in funnel_events_all]
        if funnel_events_all
        else funnel_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_events_all": funnel_events_all},
    }
    return res


async def post_funnel_stages(db: Session, raw_data: schemas.PostFunnelStages):
    funnel_id: int = raw_data.funnel_id
    stage_name: str = raw_data.stage_name
    stage_order: int = raw_data.stage_order
    expected_conversion_rate: float = raw_data.expected_conversion_rate
    url_pattern: str = raw_data.url_pattern
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "funnel_id": funnel_id,
        "created_at": created_at,
        "stage_name": stage_name,
        "updated_at": updated_at,
        "stage_order": stage_order,
        "url_pattern": url_pattern,
        "expected_conversion_rate": expected_conversion_rate,
    }
    new_funnel_stages = models.FunnelStages(**record_to_be_added)
    db.add(new_funnel_stages)
    db.commit()
    db.refresh(new_funnel_stages)
    funnel_stages_inserted_record = new_funnel_stages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_stages_inserted_record": funnel_stages_inserted_record},
    }
    return res


async def put_funnel_stages_id(db: Session, raw_data: schemas.PutFunnelStagesId):
    id: int = raw_data.id
    funnel_id: int = raw_data.funnel_id
    stage_name: str = raw_data.stage_name
    stage_order: int = raw_data.stage_order
    expected_conversion_rate: float = raw_data.expected_conversion_rate
    url_pattern: str = raw_data.url_pattern
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.FunnelStages)
    query = query.filter(and_(models.FunnelStages.id == id))
    funnel_stages_edited_record = query.first()

    if funnel_stages_edited_record:
        for key, value in {
            "id": id,
            "funnel_id": funnel_id,
            "created_at": created_at,
            "stage_name": stage_name,
            "updated_at": updated_at,
            "stage_order": stage_order,
            "url_pattern": url_pattern,
            "expected_conversion_rate": expected_conversion_rate,
        }.items():
            setattr(funnel_stages_edited_record, key, value)

        db.commit()
        db.refresh(funnel_stages_edited_record)

        funnel_stages_edited_record = (
            funnel_stages_edited_record.to_dict()
            if hasattr(funnel_stages_edited_record, "to_dict")
            else vars(funnel_stages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_stages_edited_record": funnel_stages_edited_record},
    }
    return res


async def delete_funnel_stages_id(db: Session, id: int):

    query = db.query(models.FunnelStages)
    query = query.filter(and_(models.FunnelStages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        funnel_stages_deleted = record_to_delete.to_dict()
    else:
        funnel_stages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_stages_deleted": funnel_stages_deleted},
    }
    return res


async def get_target_bases(db: Session):

    query = db.query(models.TargetBases)

    target_bases_all = query.all()
    target_bases_all = (
        [new_data.to_dict() for new_data in target_bases_all]
        if target_bases_all
        else target_bases_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"target_bases_all": target_bases_all},
    }
    return res


async def get_target_bases_id(db: Session, id: int):

    query = db.query(models.TargetBases)
    query = query.filter(and_(models.TargetBases.id == id))

    target_bases_one = query.first()

    target_bases_one = (
        (
            target_bases_one.to_dict()
            if hasattr(target_bases_one, "to_dict")
            else vars(target_bases_one)
        )
        if target_bases_one
        else target_bases_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"target_bases_one": target_bases_one},
    }
    return res


async def post_funnels(db: Session, raw_data: schemas.PostFunnels):
    name: str = raw_data.name
    description: str = raw_data.description
    is_default: int = raw_data.is_default
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "is_default": is_default,
        "updated_at": updated_at,
        "description": description,
    }
    new_funnels = models.Funnels(**record_to_be_added)
    db.add(new_funnels)
    db.commit()
    db.refresh(new_funnels)
    funnels_inserted_record = new_funnels.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnels_inserted_record": funnels_inserted_record},
    }
    return res


async def get_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def post_campaigns(db: Session, raw_data: schemas.PostCampaigns):
    created_by: int = raw_data.created_by
    name: str = raw_data.name
    campaign_code: str = raw_data.campaign_code
    product_name: str = raw_data.product_name
    start_date: str = raw_data.start_date
    end_date: str = raw_data.end_date
    budget_usd: float = raw_data.budget_usd
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "name": name,
        "status": status,
        "end_date": end_date,
        "budget_usd": budget_usd,
        "created_at": created_at,
        "created_by": created_by,
        "is_deleted": is_deleted,
        "start_date": start_date,
        "updated_at": updated_at,
        "product_name": product_name,
        "campaign_code": campaign_code,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def delete_target_bases_id(db: Session, id: int):

    query = db.query(models.TargetBases)
    query = query.filter(and_(models.TargetBases.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        target_bases_deleted = record_to_delete.to_dict()
    else:
        target_bases_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"target_bases_deleted": target_bases_deleted},
    }
    return res


async def post_campaign_segments(db: Session, raw_data: schemas.PostCampaignSegments):
    campaign_id: int = raw_data.campaign_id
    target_base_id: int = raw_data.target_base_id
    segment_name: str = raw_data.segment_name
    segment_criteria_json: str = raw_data.segment_criteria_json
    estimated_reach: int = raw_data.estimated_reach
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "campaign_id": campaign_id,
        "segment_name": segment_name,
        "target_base_id": target_base_id,
        "estimated_reach": estimated_reach,
        "segment_criteria_json": segment_criteria_json,
    }
    new_campaign_segments = models.CampaignSegments(**record_to_be_added)
    db.add(new_campaign_segments)
    db.commit()
    db.refresh(new_campaign_segments)
    campaign_segments_inserted_record = new_campaign_segments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "campaign_segments_inserted_record": campaign_segments_inserted_record
        },
    }
    return res


async def put_campaign_segments_id(
    db: Session, raw_data: schemas.PutCampaignSegmentsId
):
    id: int = raw_data.id
    campaign_id: int = raw_data.campaign_id
    target_base_id: int = raw_data.target_base_id
    segment_name: str = raw_data.segment_name
    segment_criteria_json: str = raw_data.segment_criteria_json
    estimated_reach: int = raw_data.estimated_reach
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.CampaignSegments)
    query = query.filter(and_(models.CampaignSegments.id == id))
    campaign_segments_edited_record = query.first()

    if campaign_segments_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "campaign_id": campaign_id,
            "segment_name": segment_name,
            "target_base_id": target_base_id,
            "estimated_reach": estimated_reach,
            "segment_criteria_json": segment_criteria_json,
        }.items():
            setattr(campaign_segments_edited_record, key, value)

        db.commit()
        db.refresh(campaign_segments_edited_record)

        campaign_segments_edited_record = (
            campaign_segments_edited_record.to_dict()
            if hasattr(campaign_segments_edited_record, "to_dict")
            else vars(campaign_segments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaign_segments_edited_record": campaign_segments_edited_record},
    }
    return res


async def get_funnels(db: Session):

    query = db.query(models.Funnels)

    funnels_all = query.all()
    funnels_all = (
        [new_data.to_dict() for new_data in funnels_all] if funnels_all else funnels_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnels_all": funnels_all},
    }
    return res


async def get_funnel_stages_id(db: Session, id: int):

    query = db.query(models.FunnelStages)
    query = query.filter(and_(models.FunnelStages.id == id))

    funnel_stages_one = query.first()

    funnel_stages_one = (
        (
            funnel_stages_one.to_dict()
            if hasattr(funnel_stages_one, "to_dict")
            else vars(funnel_stages_one)
        )
        if funnel_stages_one
        else funnel_stages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_stages_one": funnel_stages_one},
    }
    return res


async def get_users_id(db: Session, id: int):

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


async def delete_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "role": role,
        "email": email,
        "status": status,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_campaigns_id(db: Session, raw_data: schemas.PutCampaignsId):
    id: int = raw_data.id
    created_by: int = raw_data.created_by
    name: str = raw_data.name
    campaign_code: str = raw_data.campaign_code
    product_name: str = raw_data.product_name
    start_date: str = raw_data.start_date
    end_date: str = raw_data.end_date
    budget_usd: float = raw_data.budget_usd
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "end_date": end_date,
            "budget_usd": budget_usd,
            "created_at": created_at,
            "created_by": created_by,
            "is_deleted": is_deleted,
            "start_date": start_date,
            "updated_at": updated_at,
            "product_name": product_name,
            "campaign_code": campaign_code,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()
        db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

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


async def get_responses(db: Session):

    query = db.query(models.Responses)

    responses_all = query.all()
    responses_all = (
        [new_data.to_dict() for new_data in responses_all]
        if responses_all
        else responses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"responses_all": responses_all},
    }
    return res


async def get_funnel_stages(db: Session):

    query = db.query(models.FunnelStages)

    funnel_stages_all = query.all()
    funnel_stages_all = (
        [new_data.to_dict() for new_data in funnel_stages_all]
        if funnel_stages_all
        else funnel_stages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnel_stages_all": funnel_stages_all},
    }
    return res


async def get_funnels_id(db: Session, id: int):

    query = db.query(models.Funnels)
    query = query.filter(and_(models.Funnels.id == id))

    funnels_one = query.first()

    funnels_one = (
        (
            funnels_one.to_dict()
            if hasattr(funnels_one, "to_dict")
            else vars(funnels_one)
        )
        if funnels_one
        else funnels_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funnels_one": funnels_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "status": status,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "password_hash": password_hash,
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


async def delete_campaign_segments_id(db: Session, id: int):

    query = db.query(models.CampaignSegments)
    query = query.filter(and_(models.CampaignSegments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaign_segments_deleted = record_to_delete.to_dict()
    else:
        campaign_segments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaign_segments_deleted": campaign_segments_deleted},
    }
    return res


async def get_responses_id(db: Session, id: int):

    query = db.query(models.Responses)
    query = query.filter(and_(models.Responses.id == id))

    responses_one = query.first()

    responses_one = (
        (
            responses_one.to_dict()
            if hasattr(responses_one, "to_dict")
            else vars(responses_one)
        )
        if responses_one
        else responses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"responses_one": responses_one},
    }
    return res


async def get_campaign_segments_id(db: Session, id: int):

    query = db.query(models.CampaignSegments)
    query = query.filter(and_(models.CampaignSegments.id == id))

    campaign_segments_one = query.first()

    campaign_segments_one = (
        (
            campaign_segments_one.to_dict()
            if hasattr(campaign_segments_one, "to_dict")
            else vars(campaign_segments_one)
        )
        if campaign_segments_one
        else campaign_segments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaign_segments_one": campaign_segments_one},
    }
    return res
