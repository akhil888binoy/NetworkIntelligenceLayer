from sqlalchemy.orm import Session
from src.models.models import EventParticipant, Recommendation 



def confirm_meeting(session :Session , user_id , other_id , event_id):
        
        event_participants =  session.query(EventParticipant).filter_by(event_id=event_id , registered = True ,attended = True ).all()

        exists_user = any(event_participant.user_id == user_id for event_participant in event_participants)

        if user_id == other_id:
            raise ValueError("Both are same user")
        
        if exists_user == False: 
            raise ValueError("User didnt participate")
        
        exists_other = any(event_participant.user_id == other_id for event_participant in event_participants)

        if exists_other == False: 
                raise ValueError("Other user didnt participate")
                
        reccomendation = session.query(Recommendation).filter_by(from_user_id = user_id, to_user_id = other_id , event_id=event_id).first()
                                        
        if reccomendation is None:
                raise ValueError("recommendation not found")
                                        
        reccomendation.met = True

        session.commit()






