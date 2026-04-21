from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from database import get_db
from datetime import datetime
from pydantic import BaseModel
import models, auth

router = APIRouter(prefix="/events", tags=["Events"])

# --- Pydantic Schemas ---

class EventCreateUpdate(BaseModel):
    title: str
    start: datetime
    end: datetime
    description: Optional[str] = None

class EventResponse(BaseModel):
    EventID: int
    EventTitle: str
    StartDateTime: datetime
    EndDateTime: datetime
    EventDescription: Optional[str] = None
    CreatedBy: int
    CreatorName: str
    
    # --- NEW AUDIT FIELDS ---
    LastModifiedDate: Optional[datetime] = None
    ModifierName: Optional[str] = None

    class Config:
        from_attributes = True

# --- 1. GET ALL EVENTS (Read) ---
@router.get("/", response_model=List[EventResponse])
def get_events(db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    # Load both Creator AND Modifier information
    events = db.query(models.Event).options(
        joinedload(models.Event.creator),
        joinedload(models.Event.modifier)
    ).all()
    
    results = []
    for event in events:
        results.append({
            "EventID": event.EventID,
            "EventTitle": event.EventTitle,
            "StartDateTime": event.StartDateTime,
            "EndDateTime": event.EndDateTime,
            "EventDescription": event.EventDescription,
            "CreatedBy": event.CreatedBy,
            "CreatorName": event.creator.Username if event.creator else "Unknown",
            
            # --- NEW MAPPING ---
            "LastModifiedDate": event.LastModifiedDate,
            "ModifierName": event.modifier.Username if event.modifier else None
        })
    return results

# --- 2. CREATE EVENT (Write) ---
@router.post("/", response_model=EventResponse)
def create_event(event_data: EventCreateUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    new_event = models.Event(
        EventTitle=event_data.title,
        StartDateTime=event_data.start,
        EndDateTime=event_data.end,
        EventDescription=event_data.description,
        CreatedBy=current_user.UserID,
        CreatedDate=datetime.utcnow()
    )
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    db.refresh(new_event, attribute_names=['creator'])
    
    return {
        "EventID": new_event.EventID,
        "EventTitle": new_event.EventTitle,
        "StartDateTime": new_event.StartDateTime,
        "EndDateTime": new_event.EndDateTime,
        "EventDescription": new_event.EventDescription,
        "CreatedBy": new_event.CreatedBy,
        "CreatorName": current_user.Username,
        "LastModifiedDate": None,
        "ModifierName": None
    }

# --- 3. UPDATE EVENT (Update) ---
@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int, 
    updated_data: EventCreateUpdate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(auth.get_current_user)
):
    event_query = db.query(models.Event).filter(models.Event.EventID == event_id)
    db_event = event_query.first()

    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")

    # Update Data
    db_event.EventTitle = updated_data.title
    db_event.StartDateTime = updated_data.start
    db_event.EndDateTime = updated_data.end
    db_event.EventDescription = updated_data.description
    
    # --- UPDATE AUDIT TRAIL ---
    db_event.LastModifiedBy = current_user.UserID
    db_event.LastModifiedDate = datetime.utcnow()

    db.commit()
    db.refresh(db_event)
    
    # Load relationships for the response
    db.refresh(db_event, attribute_names=['creator', 'modifier'])

    return {
        "EventID": db_event.EventID,
        "EventTitle": db_event.EventTitle,
        "StartDateTime": db_event.StartDateTime,
        "EndDateTime": db_event.EndDateTime,
        "EventDescription": db_event.EventDescription,
        "CreatedBy": db_event.CreatedBy,
        "CreatorName": db_event.creator.Username if db_event.creator else "Unknown",
        
        # --- RETURN NEW INFO ---
        "LastModifiedDate": db_event.LastModifiedDate,
        "ModifierName": db_event.modifier.Username if db_event.modifier else "Unknown"
    }

# --- 4. DELETE EVENT (Delete) ---
@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(event_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    event_query = db.query(models.Event).filter(models.Event.EventID == event_id)
    if not event_query.first():
        raise HTTPException(status_code=404, detail="Event not found")
    
    event_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)