
import json
import os
from src.llm.llm import client, clean
from src.schemas import ReconnectionDraft
from src.models.models import User , ProfessionalUpdate , Event , Recommendation , Nudge
from sqlalchemy.orm import Session
from datetime import datetime , timedelta


def is_relevant(update : ProfessionalUpdate  , recipient : User ):
        
        needs_a = set(update.needs)
        offers_a = set(update.offers)
    
        needs_b = set(recipient.needs)
        offers_b = set(recipient.offers)
    
    
        matches_a = needs_a & offers_b
        matches_b = needs_b & offers_a

        return list(matches_a | matches_b)


def check_reconnection_eligibility( recipient : User  , author : User  , update : ProfessionalUpdate ):

        if not (recipient.opt_in and author.opt_in): return []

        if update is None:
                return []
        
        if datetime.now() - update.created_at > timedelta(days=30) :
                return []

        matches = is_relevant( update , recipient )

        return matches


def draft_reconnection(author: User , update : ProfessionalUpdate , overlap):

        prompt = f"""
        You are a professional networking assistant.

        {author.name} recently shared a professional update.
        Write a short, friendly message suggesting that the person
        receiving it reconnect with {author.name}.

        Update: {update.details}
        Overlapping needs and offers: {overlap}

        Tasks:
        1. Write the message to send.
        2. Explain in one sentence why reconnecting is worthwhile.

        Rules:
        - Only use the information above.
        - Do not invent facts, names or details.
        - Keep the message under 60 words.

        Return valid JSON with:
        - message
        - reason
        """

        response = client.responses.create(
                model=os.getenv("LLM_MODEL"),
                prompt=prompt
        )

        response_text = clean(response.output_text)

        draft_data = json.loads(response_text)

        return ReconnectionDraft.model_validate(draft_data)


def generate_nudges(session : Session ):

        recommendations = session.query(Recommendation).filter_by(met = True).all()

        for i in recommendations:
                author = session.get(User , i.from_user_id)
                recipient  = session.get(User ,i.to_user_id)

                reverse_recommendation = session.query(Recommendation).filter_by( from_user_id = i.to_user_id, to_user_id = i.from_user_id ,met = True , event_id = i.event_id).first()

                if reverse_recommendation is None:
                        continue 

                update = session.query(ProfessionalUpdate).filter_by(user_id = author.id).order_by(ProfessionalUpdate.created_at.desc()).first()

                matches =check_reconnection_eligibility(recipient=recipient , author=author , update=update)

                if len(matches) >0 :

                        existing_nudge = session.query(Nudge).filter_by(recommendation_id= i.id , update_id = update.id).first()
                                                
                        if existing_nudge is not None:
                                continue

                        

                        draft = draft_reconnection( author= author,  update= update, overlap=matches)

                        
                        
                        nudge = Nudge(
                                recommendation_id = i.id,
                                update_id = update.id,
                                reason = draft.reason,
                                message = draft.message
                        )

                        session.add(nudge)
                
                        session.commit()

        



        
        