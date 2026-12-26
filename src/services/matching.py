import json
import os
from src.schemas import MatchExplanation
from src.llm.llm import client, clean
from sqlalchemy.orm import Session 
from src.models.models import EventParticipant , User , Recommendation

def calculate_match_score(user_a: User , user_b : User):


    needs_a = set(user_a.needs)
    offers_a = set(user_a.offers)

    needs_b = set(user_b.needs)
    offers_b = set(user_b.offers)


    matches_a = needs_a & offers_b
    matches_b = needs_b & offers_a

    shared_interests = set(user_a.interests) & set(user_b.interests)

    score = 3 * (len(matches_a) + len(matches_b)) + len(shared_interests)

    return score


def find_matches( session: Session  , event_id):

    if event_id is None:
            raise ValueError("event_id is required") 

    event_participants =  session.query(EventParticipant).filter_by(event_id=event_id , registered = True).all()
    
    if len(event_participants) == 0  : raise ValueError("event_participants not found")

    for event_user_a in event_participants:

        for event_user_b in event_participants:

            if event_user_a.user_id == event_user_b.user_id:
                continue

            user_a = session.get(User , event_user_a.user_id)
            user_b = session.get(User , event_user_b.user_id)

            if not user_a.opt_in or not user_b.opt_in:
                continue

            score = calculate_match_score(user_a, user_b)

            if score == 0:
                continue

            reccomendation=  session.query(Recommendation).filter_by(event_id=event_id , from_user_id = user_a.id , to_user_id = user_b.id).all()

            if reccomendation :
                continue

            explaination = explain_match(user_a=user_a , user_b= user_b , match_score=score)

            new_reccomendation = Recommendation(
                event_id=event_id,
                from_user_id= user_a.id,
                to_user_id = user_b.id,
                score = score ,
                reason =  explaination.reason ,
                icebreakers = explaination.icebreakers
                )

            session.add(new_reccomendation)
            session.commit()


def explain_match(user_a : User , user_b : User , match_score):


    prompt = f"""
        You are a professional networking assistant.

        Person A: {user_a.name}
        Role: {user_a.role}
        Industry: {user_a.industry}
        Needs: {user_a.needs}
        Offers: {user_a.offers}
        Interests: {user_a.interests}

        Person B: {user_b.name}
        Role: {user_b.role}
        Industry: {user_b.industry}
        Needs: {user_b.needs}
        Offers: {user_b.offers}
        Interests: {user_b.interests}

        Compatibility score: {match_score}

        Scoring rules:
        - Each need/offer match contributes 3 points.
        - Each shared interest contributes 1 point.
        - Matches are checked in both directions.

        Tasks:
        1. Explain why these people could benefit from meeting.
        2. Generate exactly two personalized icebreakers.

        Rules:
        - Only use information from the profiles.
        - Do not invent compatibility.
        - Keep the explanation concise.

        Return valid JSON with:
        - reason
        - icebreakers
        """

    response = client.responses.create(
        model=os.getenv("LLM_MODEL"),
        prompt=prompt
    )

    response_text = clean(response.output_text)


    explanation_data = json.loads(response_text)

    explanation = MatchExplanation.model_validate(explanation_data)

    return explanation




