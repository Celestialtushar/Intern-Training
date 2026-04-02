from typing import List, Optional

from fastapi import APIRouter, BackgroundTasks, Depends, Query
from sqlalchemy.orm import Session

from database import get_db
from decorators.jwt_auth import get_current_user
from models.schemas import LoanCreate, LoanResponse
from services.loan_service import LoanService
from services.user_service import UserService
from utils.notifications import notify_loan_applied

router = APIRouter(prefix="/loans", tags=["Loans - User"])


@router.post("", response_model=LoanResponse, status_code=201)
def apply_loan(
    data: LoanCreate,
    background_tasks: BackgroundTasks,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Apply for a new loan."""
    service = LoanService(db)
    loan = service.apply_loan(data, current_user)
    background_tasks.add_task(
        notify_loan_applied, loan.id, current_user.username, loan.purpose.value, loan.amount
    )
    return loan


@router.get("/my", response_model=List[LoanResponse])
def my_loans(
    status: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get all loans for the current user."""
    service = LoanService(db)
    return service.get_my_loans(current_user, status=status, page=page, limit=limit)


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan(
    loan_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get loan details (users can only see their own loans)."""
    service = LoanService(db)
    loan = service.get_loan_by_id(loan_id)
    
    # Users can only view their own loans
    if loan.user_id != current_user.id and current_user.role.value != "admin":
        from exceptions.custom_exceptions import ForbiddenError
        raise ForbiddenError("You can only view your own loans")
    
    return loan


@router.get("/my/{loan_id}", response_model=LoanResponse)
def my_loan_detail(
    loan_id: int,
    user_id: int = Query(...),
    db: Session = Depends(get_db),
):
    user = UserService(db).get_by_id(user_id)
    service = LoanService(db)
    return service.get_my_loan(loan_id, user)
