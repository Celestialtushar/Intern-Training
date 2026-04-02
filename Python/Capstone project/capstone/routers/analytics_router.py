from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from decorators.jwt_auth import get_current_admin
from models.schemas import AnalyticsSummary
from services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/summary", response_model=AnalyticsSummary)
def get_summary(
    current_admin = Depends(get_current_admin),
    db: Session = Depends(get_db),
):
    """Get analytics summary (admin only)."""
    return AnalyticsService(db).get_summary()
