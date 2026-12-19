from data import ATTENDANCE , ATTENDEES , EVENTS , MEETING_CONFIRMATIONS


def generate_relationship(event_id):
    actual_attendees = []


    for user_id in ATTENDANCE[event_id]:
        for user in ATTENDEES:
            if user["id"] == user_id:
                actual_attendees.append(user)


    event_date = ''

    for event in EVENTS:
        if event["id"] == event_id:
            event_date = event["date"]

    
    relationships =[]

    for i in range(len(actual_attendees)):
        for j in range(i + 1, len(actual_attendees)):
            user_a = actual_attendees[i]
            user_b = actual_attendees[j]
            for confirm in MEETING_CONFIRMATIONS:
                if (
                    confirm["user_a"] == user_a["id"]
                    and confirm["user_b"] == user_b["id"]
                    and confirm["event_id"] == event_id
                    and confirm["user_a_confirmed"]
                    and confirm["user_b_confirmed"]
                ):                    
                    relationships.append({
                        "user_a": user_a["id"],
                        "user_b": user_b["id"],
                        "event_id": event_id,
                        "event_date": event_date
                    })

    return relationships



