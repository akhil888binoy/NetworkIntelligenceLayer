"""Seed only Users, Events and EventParticipants from data.py. Everything else is app-generated."""
from datetime import date

from src.database.database import SessionLocal
from src.models.models import Event, EventParticipant, User
from data import ATTENDEES, ATTENDANCE, EVENTS, GUEST_LISTS


def seed():
    with SessionLocal() as s:
        if s.query(User).first():  # ponytail: all-or-nothing guard, no per-row upsert
            print("already seeded")
            return
        s.add_all(User(id=a["id"], name=a["name"], bio=a["bio"], opt_in=a["opt_in"]) for a in ATTENDEES)
        s.add_all(Event(**{**e, "date": date.fromisoformat(e["date"])}) for e in EVENTS)
        s.flush()  # users/events must exist before participants (FKs)
        s.add_all(
            EventParticipant(user_id=u, event_id=eid, registered=True, attended=u in ATTENDANCE[eid])
            for eid, users in GUEST_LISTS.items()
            for u in users
        )
        s.commit()
        print("seeded")


if __name__ == "__main__":
    seed()
