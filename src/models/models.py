from datetime import date, datetime

from sqlalchemy import JSON, ForeignKey, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from src.database.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    bio: Mapped[str] = mapped_column(Text, default="")
    opt_in: Mapped[bool] = mapped_column(default=False)
    role: Mapped[str] = mapped_column(String, default="")
    industry: Mapped[str] = mapped_column(String, default="")
    needs: Mapped[list] = mapped_column(JSON, default=list)
    offers: Mapped[list] = mapped_column(JSON, default=list)
    interests: Mapped[list] = mapped_column(JSON, default=list)


class Event(Base):
    __tablename__ = "events"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    date: Mapped[date]
    location: Mapped[str] = mapped_column(String, default="")


class EventParticipant(Base):
    __tablename__ = "event_participants"
    __table_args__ = (UniqueConstraint("user_id", "event_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    event_id: Mapped[str] = mapped_column(ForeignKey("events.id"))
    registered: Mapped[bool] = mapped_column(default=True)
    attended: Mapped[bool] = mapped_column(default=False)


class Recommendation(Base):
    __tablename__ = "recommendations"
    __table_args__ = (UniqueConstraint("event_id", "from_user_id", "to_user_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    event_id: Mapped[str] = mapped_column(ForeignKey("events.id"))
    from_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    to_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    score: Mapped[int]
    reason: Mapped[str] = mapped_column(Text, default="")
    icebreakers: Mapped[list] = mapped_column(JSON, default=list)


class Relationship(Base):
    __tablename__ = "relationships"
    # ponytail: callers must store the pair in sorted order (user_a_id < user_b_id) so the unique key dedupes
    __table_args__ = (UniqueConstraint("event_id", "user_a_id", "user_b_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    event_id: Mapped[str] = mapped_column(ForeignKey("events.id"))
    user_a_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    user_b_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    user_a_confirmed: Mapped[bool] = mapped_column(default=False)
    user_b_confirmed: Mapped[bool] = mapped_column(default=False)
    confirmed_at: Mapped[datetime | None]  # set when both have confirmed


class ProfessionalUpdate(Base):
    __tablename__ = "professional_updates"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))
    text: Mapped[str] = mapped_column(Text)
    change_type: Mapped[str] = mapped_column(String, default="")
    details: Mapped[str] = mapped_column(Text, default="")
    needs: Mapped[list] = mapped_column(JSON, default=list)
    offers: Mapped[list] = mapped_column(JSON, default=list)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class Nudge(Base):
    __tablename__ = "nudges"
    __table_args__ = (UniqueConstraint("relationship_id", "update_id"),)  # blocks duplicate nudges

    id: Mapped[int] = mapped_column(primary_key=True)
    relationship_id: Mapped[int] = mapped_column(ForeignKey("relationships.id"))
    update_id: Mapped[int] = mapped_column(ForeignKey("professional_updates.id"))
    reason: Mapped[str] = mapped_column(Text, default="")
    message: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
