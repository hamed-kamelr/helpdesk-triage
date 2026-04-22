from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database import get_db
from backend.models import Ticket
from backend.schemas import TicketCreate, TicketOut, StatusUpdate, StatsOut
from backend.services.classifier import classify_ticket
from backend.services.responder import generate_response
from backend.services.router import assign_queue

router = APIRouter(prefix="/api", tags=["tickets"])

VALID_STATUSES = {"open", "in_progress", "resolved", "closed"}


@router.post("/tickets", response_model=TicketOut, status_code=201)
async def create_ticket(payload: TicketCreate, db: AsyncSession = Depends(get_db)):
    classification = await classify_ticket(payload.title, payload.description)
    category = classification["category"]
    urgency = classification["urgency"]
    reasoning = classification["reasoning"]
    queue = assign_queue(category, urgency)
    suggested = await generate_response(payload.title, payload.description, category, urgency)

    ticket = Ticket(
        title=payload.title,
        description=payload.description,
        submitter_name=payload.submitter_name,
        submitter_email=payload.submitter_email,
        category=category,
        urgency=urgency,
        assigned_queue=queue,
        ai_reasoning=reasoning,
        suggested_response=suggested,
    )
    db.add(ticket)
    await db.commit()
    await db.refresh(ticket)
    return ticket


@router.get("/tickets", response_model=list[TicketOut])
async def list_tickets(
    status: str | None = None,
    urgency: str | None = None,
    category: str | None = None,
    db: AsyncSession = Depends(get_db),
):
    query = select(Ticket).order_by(Ticket.created_at.desc())
    if status:
        query = query.where(Ticket.status == status)
    if urgency:
        query = query.where(Ticket.urgency == urgency)
    if category:
        query = query.where(Ticket.category == category)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/tickets/{ticket_id}", response_model=TicketOut)
async def get_ticket(ticket_id: int, db: AsyncSession = Depends(get_db)):
    ticket = await db.get(Ticket, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.patch("/tickets/{ticket_id}/status", response_model=TicketOut)
async def update_status(ticket_id: int, payload: StatusUpdate, db: AsyncSession = Depends(get_db)):
    if payload.status not in VALID_STATUSES:
        raise HTTPException(status_code=400, detail=f"Invalid status. Choose from: {VALID_STATUSES}")
    ticket = await db.get(Ticket, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    ticket.status = payload.status
    await db.commit()
    await db.refresh(ticket)
    return ticket


@router.post("/tickets/{ticket_id}/regenerate", response_model=TicketOut)
async def regenerate_ai(ticket_id: int, db: AsyncSession = Depends(get_db)):
    ticket = await db.get(Ticket, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    classification = await classify_ticket(ticket.title, ticket.description)
    ticket.category = classification["category"]
    ticket.urgency = classification["urgency"]
    ticket.ai_reasoning = classification["reasoning"]
    ticket.assigned_queue = assign_queue(ticket.category, ticket.urgency)
    ticket.suggested_response = await generate_response(
        ticket.title, ticket.description, ticket.category, ticket.urgency
    )
    await db.commit()
    await db.refresh(ticket)
    return ticket


@router.get("/stats", response_model=StatsOut)
async def get_stats(db: AsyncSession = Depends(get_db)):
    total_result = await db.execute(select(func.count()).select_from(Ticket))
    total = total_result.scalar()

    status_result = await db.execute(
        select(Ticket.status, func.count()).group_by(Ticket.status)
    )
    urgency_result = await db.execute(
        select(Ticket.urgency, func.count()).group_by(Ticket.urgency)
    )
    category_result = await db.execute(
        select(Ticket.category, func.count()).group_by(Ticket.category)
    )

    return StatsOut(
        total=total or 0,
        by_status=dict(status_result.all()),
        by_urgency=dict(urgency_result.all()),
        by_category=dict(category_result.all()),
    )
