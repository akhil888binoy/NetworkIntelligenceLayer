



def is_relevant(person_a, person_b):

    matches = []

    for need in person_a["needs"]:
        for offer in person_b["offers"]:
            if need == offer:
                matches.append(need)

    for need in person_b["needs"]:
        for offer in person_a["offers"]:
            if need == offer:
                matches.append(need)

    return matches





def check_reconnection_eligibility(person_a , person_b , update):




