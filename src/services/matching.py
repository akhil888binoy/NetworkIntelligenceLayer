import json
import os
from src.schemas import MatchExplanation
from src.llm.llm import client, clean


def calculate_match_score(user_a , user_b):

    profile_a = user_a["profile"]
    profile_b = user_b['profile']

    needs_a = set(profile_a.needs)
    offers_a = set(profile_a.offers)

    needs_b = set(profile_b.needs)
    offers_b = set(profile_b.offers)


    matches_a = needs_a & offers_b
    matches_b = needs_b & offers_a

    shared_interests = set(profile_a.interests) & set(profile_b.interests)

    score = 3 * (len(matches_a) + len(matches_b)) + len(shared_interests)

    return score


def find_matches(attendees):

    recommendations = {}

    for user_a in attendees:

        recommendations[user_a["id"]] = []

        for user_b in attendees:

            if user_a["id"] == user_b["id"]:
                continue

            if not user_a["opt_in"] or not user_b["opt_in"]:
                continue

            score = calculate_match_score(user_a, user_b)

            if score == 0:
                continue

            recommendations[user_a["id"]].append({
                "user_id": user_b["id"],
                "name": user_b["name"],
                "score": score
            })

        recommendations[user_a["id"]].sort(
            key=lambda x: x["score"],
            reverse=True
        )

        recommendations[user_a["id"]] = recommendations[user_a["id"]][:2]

    return recommendations




def explain_match(user_a , user_b , match_score):

    profile_a = user_a["profile"]
    profile_b = user_b["profile"]

    profile_a_data = profile_a.model_dump()
    profile_b_data = profile_b.model_dump()

    prompt = f"""
        You are a professional networking assistant.

        Person A: {user_a["name"]}
        Profile: {profile_a_data}

        Person B: {user_b["name"]}
        Profile: {profile_b_data}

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




