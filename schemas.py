from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    created_by: Optional[int]=None
    name: Optional[str]=None
    campaign_code: Optional[str]=None
    product_name: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    budget_usd: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadCampaigns(BaseModel):
    created_by: Optional[int]=None
    name: Optional[str]=None
    campaign_code: Optional[str]=None
    product_name: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    budget_usd: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class TargetBases(BaseModel):
    created_by: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    source_system: Optional[str]=None
    total_records: Optional[int]=None
    last_refreshed_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadTargetBases(BaseModel):
    created_by: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    source_system: Optional[str]=None
    total_records: Optional[int]=None
    last_refreshed_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class CampaignSegments(BaseModel):
    campaign_id: Optional[int]=None
    target_base_id: Optional[int]=None
    segment_name: Optional[str]=None
    segment_criteria_json: Optional[str]=None
    estimated_reach: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCampaignSegments(BaseModel):
    campaign_id: Optional[int]=None
    target_base_id: Optional[int]=None
    segment_name: Optional[str]=None
    segment_criteria_json: Optional[str]=None
    estimated_reach: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Responses(BaseModel):
    campaign_segment_id: Optional[int]=None
    external_user_identifier: Optional[str]=None
    response_type: Optional[str]=None
    response_timestamp: Optional[Any]=None
    details_json: Optional[str]=None
    is_conversion: Optional[int]=None
    created_at: Optional[Any]=None


class ReadResponses(BaseModel):
    campaign_segment_id: Optional[int]=None
    external_user_identifier: Optional[str]=None
    response_type: Optional[str]=None
    response_timestamp: Optional[Any]=None
    details_json: Optional[str]=None
    is_conversion: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Funnels(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadFunnels(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FunnelStages(BaseModel):
    funnel_id: Optional[int]=None
    stage_name: Optional[str]=None
    stage_order: Optional[int]=None
    expected_conversion_rate: Optional[float]=None
    url_pattern: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadFunnelStages(BaseModel):
    funnel_id: Optional[int]=None
    stage_name: Optional[str]=None
    stage_order: Optional[int]=None
    expected_conversion_rate: Optional[float]=None
    url_pattern: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FunnelEvents(BaseModel):
    campaign_segment_id: Optional[int]=None
    funnel_stage_id: Optional[int]=None
    external_user_identifier: Optional[str]=None
    event_timestamp: Optional[Any]=None
    event_type: Optional[str]=None
    source_url: Optional[str]=None
    target_cta_clicked: Optional[str]=None
    is_conversion_event: Optional[int]=None
    created_at: Optional[Any]=None


class ReadFunnelEvents(BaseModel):
    campaign_segment_id: Optional[int]=None
    funnel_stage_id: Optional[int]=None
    external_user_identifier: Optional[str]=None
    event_timestamp: Optional[Any]=None
    event_type: Optional[str]=None
    source_url: Optional[str]=None
    target_cta_clicked: Optional[str]=None
    is_conversion_event: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostFunnelEvents(BaseModel):
    campaign_segment_id: Optional[int]=None
    funnel_stage_id: Optional[int]=None
    external_user_identifier: Optional[str]=None
    event_timestamp: Optional[str]=None
    event_type: Optional[str]=None
    source_url: Optional[str]=None
    target_cta_clicked: Optional[str]=None
    is_conversion_event: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFunnelEventsId(BaseModel):
    id: Optional[int]=None
    campaign_segment_id: Optional[int]=None
    funnel_stage_id: Optional[int]=None
    external_user_identifier: Optional[str]=None
    event_timestamp: Optional[str]=None
    event_type: Optional[str]=None
    source_url: Optional[str]=None
    target_cta_clicked: Optional[str]=None
    is_conversion_event: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostResponses(BaseModel):
    campaign_segment_id: Optional[int]=None
    external_user_identifier: Optional[str]=None
    response_type: Optional[str]=None
    response_timestamp: Optional[str]=None
    details_json: Optional[str]=None
    is_conversion: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutResponsesId(BaseModel):
    id: Optional[int]=None
    campaign_segment_id: Optional[int]=None
    external_user_identifier: Optional[str]=None
    response_type: Optional[str]=None
    response_timestamp: Optional[str]=None
    details_json: Optional[str]=None
    is_conversion: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTargetBases(BaseModel):
    created_by: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    source_system: Optional[str]=None
    total_records: Optional[int]=None
    last_refreshed_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutFunnelsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTargetBasesId(BaseModel):
    id: Optional[int]=None
    created_by: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    source_system: Optional[str]=None
    total_records: Optional[int]=None
    last_refreshed_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostFunnelStages(BaseModel):
    funnel_id: Optional[int]=None
    stage_name: Optional[str]=None
    stage_order: Optional[int]=None
    expected_conversion_rate: Optional[Any]=None
    url_pattern: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFunnelStagesId(BaseModel):
    id: Optional[int]=None
    funnel_id: Optional[int]=None
    stage_name: Optional[str]=None
    stage_order: Optional[int]=None
    expected_conversion_rate: Optional[Any]=None
    url_pattern: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFunnels(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCampaigns(BaseModel):
    created_by: Optional[int]=None
    name: Optional[str]=None
    campaign_code: Optional[str]=None
    product_name: Optional[str]=None
    start_date: Optional[str]=None
    end_date: Optional[str]=None
    budget_usd: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostCampaignSegments(BaseModel):
    campaign_id: Optional[int]=None
    target_base_id: Optional[int]=None
    segment_name: Optional[str]=None
    segment_criteria_json: Optional[str]=None
    estimated_reach: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignSegmentsId(BaseModel):
    id: Optional[int]=None
    campaign_id: Optional[int]=None
    target_base_id: Optional[int]=None
    segment_name: Optional[str]=None
    segment_criteria_json: Optional[str]=None
    estimated_reach: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Optional[int]=None
    created_by: Optional[int]=None
    name: Optional[str]=None
    campaign_code: Optional[str]=None
    product_name: Optional[str]=None
    start_date: Optional[str]=None
    end_date: Optional[str]=None
    budget_usd: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True

