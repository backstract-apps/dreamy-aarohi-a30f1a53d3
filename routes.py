from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/funnel_events/id/')
async def get_funnel_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_funnel_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/campaign_segments/')
async def get_campaign_segments(db: Session = Depends(get_db)):
    try:
        return await service.get_campaign_segments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/funnel_events/')
async def post_funnel_events(raw_data: schemas.PostFunnelEvents, db: Session = Depends(get_db)):
    try:
        return await service.post_funnel_events(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/funnel_events/id/')
async def put_funnel_events_id(raw_data: schemas.PutFunnelEventsId, db: Session = Depends(get_db)):
    try:
        return await service.put_funnel_events_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/funnel_events/id/')
async def delete_funnel_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_funnel_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/campaigns/')
async def get_campaigns(db: Session = Depends(get_db)):
    try:
        return await service.get_campaigns(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/responses/')
async def post_responses(raw_data: schemas.PostResponses, db: Session = Depends(get_db)):
    try:
        return await service.post_responses(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/responses/id/')
async def put_responses_id(raw_data: schemas.PutResponsesId, db: Session = Depends(get_db)):
    try:
        return await service.put_responses_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/responses/id/')
async def delete_responses_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_responses_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/target_bases/')
async def post_target_bases(raw_data: schemas.PostTargetBases, db: Session = Depends(get_db)):
    try:
        return await service.post_target_bases(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/funnels/id/')
async def put_funnels_id(raw_data: schemas.PutFunnelsId, db: Session = Depends(get_db)):
    try:
        return await service.put_funnels_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/target_bases/id/')
async def put_target_bases_id(raw_data: schemas.PutTargetBasesId, db: Session = Depends(get_db)):
    try:
        return await service.put_target_bases_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/funnels/id/')
async def delete_funnels_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_funnels_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/funnel_events/')
async def get_funnel_events(db: Session = Depends(get_db)):
    try:
        return await service.get_funnel_events(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/funnel_stages/')
async def post_funnel_stages(raw_data: schemas.PostFunnelStages, db: Session = Depends(get_db)):
    try:
        return await service.post_funnel_stages(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/funnel_stages/id/')
async def put_funnel_stages_id(raw_data: schemas.PutFunnelStagesId, db: Session = Depends(get_db)):
    try:
        return await service.put_funnel_stages_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/funnel_stages/id/')
async def delete_funnel_stages_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_funnel_stages_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/target_bases/')
async def get_target_bases(db: Session = Depends(get_db)):
    try:
        return await service.get_target_bases(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/target_bases/id/')
async def get_target_bases_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_target_bases_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/funnels/')
async def post_funnels(raw_data: schemas.PostFunnels, db: Session = Depends(get_db)):
    try:
        return await service.post_funnels(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/campaigns/id/')
async def get_campaigns_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_campaigns_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/campaigns/')
async def post_campaigns(raw_data: schemas.PostCampaigns, db: Session = Depends(get_db)):
    try:
        return await service.post_campaigns(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/target_bases/id/')
async def delete_target_bases_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_target_bases_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/campaign_segments/')
async def post_campaign_segments(raw_data: schemas.PostCampaignSegments, db: Session = Depends(get_db)):
    try:
        return await service.post_campaign_segments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/campaign_segments/id/')
async def put_campaign_segments_id(raw_data: schemas.PutCampaignSegmentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_campaign_segments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/funnels/')
async def get_funnels(db: Session = Depends(get_db)):
    try:
        return await service.get_funnels(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/funnel_stages/id/')
async def get_funnel_stages_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_funnel_stages_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/campaigns/id/')
async def delete_campaigns_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_campaigns_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/campaigns/id/')
async def put_campaigns_id(raw_data: schemas.PutCampaignsId, db: Session = Depends(get_db)):
    try:
        return await service.put_campaigns_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/responses/')
async def get_responses(db: Session = Depends(get_db)):
    try:
        return await service.get_responses(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/funnel_stages/')
async def get_funnel_stages(db: Session = Depends(get_db)):
    try:
        return await service.get_funnel_stages(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/funnels/id/')
async def get_funnels_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_funnels_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/campaign_segments/id/')
async def delete_campaign_segments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_campaign_segments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/responses/id/')
async def get_responses_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_responses_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/campaign_segments/id/')
async def get_campaign_segments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_campaign_segments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

