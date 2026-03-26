from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import PriceAlerts
from app.schemas import PriceAlerts as PriceAlertsSchema, PriceAlertsCreate, PriceAlertsUpdate

router = APIRouter(prefix="/api/alerts", tags=["alerts"])

@router.get("", response_model=List[PriceAlertsSchema])
async def get_price_alerts(
    user_id: int = Query(..., description="用户ID"),
    is_triggered: bool = Query(None, description="是否已触发"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    query = db.query(PriceAlerts).filter(PriceAlerts.user_id == user_id)
    if is_triggered is not None:
        query = query.filter(PriceAlerts.is_triggered == is_triggered)
    alerts = query.offset(skip).limit(limit).all()
    return alerts

@router.get("/{user_id}/{code}", response_model=PriceAlertsSchema)
async def get_price_alert(user_id: int, code: str, db: Session = Depends(get_db)):
    alert = db.query(PriceAlerts).filter(
        PriceAlerts.user_id == user_id,
        PriceAlerts.code == code
    ).first()
    if alert is None:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert

@router.post("", response_model=PriceAlertsSchema)
async def create_price_alert(alert: PriceAlertsCreate, db: Session = Depends(get_db)):
    db_alert = db.query(PriceAlerts).filter(
        PriceAlerts.user_id == alert.user_id,
        PriceAlerts.code == alert.code
    ).first()
    if db_alert:
        raise HTTPException(status_code=400, detail="Alert already exists for this stock")
    db_alert = PriceAlerts(**alert.model_dump())
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    return db_alert

@router.put("/{user_id}/{code}", response_model=PriceAlertsSchema)
async def update_price_alert(user_id: int, code: str, alert: PriceAlertsUpdate, db: Session = Depends(get_db)):
    db_alert = db.query(PriceAlerts).filter(
        PriceAlerts.user_id == user_id,
        PriceAlerts.code == code
    ).first()
    if db_alert is None:
        raise HTTPException(status_code=404, detail="Alert not found")
    for key, value in alert.model_dump(exclude_unset=True).items():
        setattr(db_alert, key, value)
    db.commit()
    db.refresh(db_alert)
    return db_alert

@router.delete("/{user_id}/{code}")
async def delete_price_alert(user_id: int, code: str, db: Session = Depends(get_db)):
    db_alert = db.query(PriceAlerts).filter(
        PriceAlerts.user_id == user_id,
        PriceAlerts.code == code
    ).first()
    if db_alert is None:
        raise HTTPException(status_code=404, detail="Alert not found")
    db.delete(db_alert)
    db.commit()
    return {"message": "Alert deleted successfully"}