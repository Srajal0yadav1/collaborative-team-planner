from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship # <--- Added this
from database import Base
from datetime import datetime # <--- Added this

class User(Base):
    __tablename__ = "Users"
    UserID = Column(Integer, primary_key=True, index=True)
    Username = Column(String(50), unique=True, index=True)
    PasswordHash = Column(String(255))
    # We use 'UserRole' because 'Role' is a reserved keyword in SQL Server
    UserRole = Column(String(20), default="User") 

class Event(Base):
    __tablename__ = "Events"
    EventID = Column(Integer, primary_key=True, index=True)
    EventTitle = Column(String(100))
    StartDateTime = Column(DateTime)
    EndDateTime = Column(DateTime)
    # We use 'EventDescription' because 'Description' is a keyword
    EventDescription = Column(String(255), nullable=True)
    
    # --- AUDIT TRAIL (NEW) ---
    CreatedBy = Column(Integer, ForeignKey("Users.UserID"))
    CreatedDate = Column(DateTime, default=datetime.utcnow) # <--- Tracks creation time
    
    LastModifiedBy = Column(Integer, ForeignKey("Users.UserID"), nullable=True) # <--- Tracks who edited
    LastModifiedDate = Column(DateTime, nullable=True) # <--- Tracks when they edited
    
    # --- RELATIONSHIPS ---
    # These let us fetch the actual Usernames (e.g. "Srajal") later
    creator = relationship("User", foreign_keys=[CreatedBy])
    modifier = relationship("User", foreign_keys=[LastModifiedBy])













# from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
# from database import Base

# class User(Base):
#     __tablename__ = "Users"
#     UserID = Column(Integer, primary_key=True, index=True)
#     Username = Column(String(50), unique=True, index=True)
#     PasswordHash = Column(String(255))
#     UserRole = Column(String(20)) # Matches your DB

# class Event(Base):
#     __tablename__ = "Events"
#     EventID = Column(Integer, primary_key=True, index=True)
#     EventTitle = Column(String(100))
#     StartDateTime = Column(DateTime)
#     EndDateTime = Column(DateTime)
#     EventDescription = Column(String)
#     CreatedBy = Column(Integer, ForeignKey("Users.UserID"))