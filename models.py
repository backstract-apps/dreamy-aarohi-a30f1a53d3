from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Campaigns(Base):
    __tablename__ = 'campaigns'
    id = Column(Integer, primary_key=True, autoincrement=True )
    created_by = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    campaign_code = Column(String, primary_key=False )
    product_name = Column(String, primary_key=False )
    start_date = Column(String, primary_key=False )
    end_date = Column(String, primary_key=False )
    budget_usd = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class TargetBases(Base):
    __tablename__ = 'target_bases'
    id = Column(Integer, primary_key=True, autoincrement=True )
    created_by = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    source_system = Column(String, primary_key=False )
    total_records = Column(Integer, primary_key=False )
    last_refreshed_at = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class CampaignSegments(Base):
    __tablename__ = 'campaign_segments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    campaign_id = Column(Integer, primary_key=False )
    target_base_id = Column(Integer, primary_key=False )
    segment_name = Column(String, primary_key=False )
    segment_criteria_json = Column(String, primary_key=False )
    estimated_reach = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Responses(Base):
    __tablename__ = 'responses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    campaign_segment_id = Column(Integer, primary_key=False )
    external_user_identifier = Column(String, primary_key=False )
    response_type = Column(String, primary_key=False )
    response_timestamp = Column(String, primary_key=False )
    details_json = Column(String, primary_key=False )
    is_conversion = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )


class Funnels(Base):
    __tablename__ = 'funnels'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class FunnelStages(Base):
    __tablename__ = 'funnel_stages'
    id = Column(Integer, primary_key=True, autoincrement=True )
    funnel_id = Column(Integer, primary_key=False )
    stage_name = Column(String, primary_key=False )
    stage_order = Column(Integer, primary_key=False )
    expected_conversion_rate = Column(Float, primary_key=False )
    url_pattern = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class FunnelEvents(Base):
    __tablename__ = 'funnel_events'
    id = Column(Integer, primary_key=True, autoincrement=True )
    campaign_segment_id = Column(Integer, primary_key=False )
    funnel_stage_id = Column(Integer, primary_key=False )
    external_user_identifier = Column(String, primary_key=False )
    event_timestamp = Column(String, primary_key=False )
    event_type = Column(String, primary_key=False )
    source_url = Column(String, primary_key=False )
    target_cta_clicked = Column(String, primary_key=False )
    is_conversion_event = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )


