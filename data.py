"""Fake attendees, events, attendance and professional updates."""

ATTENDEES = [
    {"id": "user_1", "name": "Ava", "bio": "Founder building a fintech startup. Looking for seed investors and a senior backend engineer.", "opt_in": True},
    {"id": "user_2", "name": "Ben", "bio": "Angel investor, ex-banker. Backs early-stage fintech and climate companies.", "opt_in": True},
    {"id": "user_3", "name": "Chloe", "bio": "Staff ML engineer at a logistics company. Interested in joining an early startup.", "opt_in": True},
    {"id": "user_4", "name": "Dev", "bio": "Product designer freelancing for B2B SaaS. Wants to move into a founding-designer role.", "opt_in": True},
    {"id": "user_5", "name": "Elena", "bio": "VC associate at a seed fund focused on AI infrastructure.", "opt_in": True},
    {"id": "user_6", "name": "Farid", "bio": "Serial founder, exited a payments company. Now advising and writing about regulation.", "opt_in": True},
    {"id": "user_7", "name": "Grace", "bio": "Head of growth at a consumer app. Looking for a cofounder for a health-tech idea.", "opt_in": True},
    {"id": "user_8", "name": "Hiro", "bio": "Backend engineer, Rust and distributed systems. Open to startup roles.", "opt_in": True},
    {"id": "user_9", "name": "Isla", "bio": "Journalist covering startups and venture capital. Always looking for founder stories.", "opt_in": True},
    {"id": "user_10", "name": "Jon", "bio": "Corporate lawyer specialising in startup financings and employment equity.", "opt_in": True},
    {"id": "user_11", "name": "Kira", "bio": "Climate-tech founder building battery recycling. Raising a pre-seed round.", "opt_in": True},
    {"id": "user_12", "name": "Leo", "bio": "Data scientist exploring AI for healthcare. Wants to meet clinicians and founders.", "opt_in": True},
    {"id": "user_13", "name": "Maya", "bio": "Operations lead scaling a marketplace startup. Hiring ops and support managers.", "opt_in": True},
    {"id": "user_14", "name": "Nate", "bio": "Sales consultant for enterprise software. Prefers not to be contacted after events.", "opt_in": False},
    {"id": "user_15", "name": "Odette", "bio": "Corporate innovation manager scouting startups. Prefers to keep her details private.", "opt_in": False},
]

EVENTS = [
    {"id": "event_1", "name": "Founders & Funders Mixer", "date": "2026-10-01", "location": "London"},
    {"id": "event_2", "name": "AI in Practice Meetup", "date": "2026-10-22", "location": "London"},
]

# Who registered.
GUEST_LISTS = {
    "event_1": ["user_1", "user_2", "user_3", "user_5", "user_6", "user_7", "user_9", "user_10", "user_11", "user_14"],
    "event_2": ["user_1", "user_3", "user_4", "user_5", "user_8", "user_12", "user_13", "user_15", "user_7", "user_11"],
}

# Who actually showed up. user_9 (event_1) is the one no-show.
ATTENDANCE = {
    "event_1": ["user_1", "user_2", "user_3", "user_5", "user_6", "user_7", "user_10", "user_11", "user_14"],
    "event_2": ["user_1", "user_3", "user_4", "user_5", "user_8", "user_12", "user_13", "user_15", "user_7", "user_11"],
}

# Unstructured updates over eight weeks (week 1 = week after event_1).
UPDATES = [
    {"user_id": "user_1", "week": 1, "text": "Closed a small angel round, now hiring our first backend engineer."},
    {"user_id": "user_1", "week": 6, "text": "Launched our beta with two partner banks. Struggling with compliance questions."},
    {"user_id": "user_2", "week": 2, "text": "Made my third fintech investment this year. Keen to see more payments startups."},
    {"user_id": "user_3", "week": 3, "text": "Handed in my notice. Taking a month off before joining an early-stage startup."},
    {"user_id": "user_3", "week": 7, "text": "Started consulting for two startups on ML infrastructure."},
    {"user_id": "user_4", "week": 4, "text": "Finished a big redesign project and I'm now looking for a full-time founding role."},
    {"user_id": "user_5", "week": 2, "text": "Our fund is opening a new AI infrastructure thesis. Taking pitches."},
    {"user_id": "user_6", "week": 5, "text": "Published an essay on upcoming payments regulation. Happy to chat with founders."},
    {"user_id": "user_7", "week": 3, "text": "Left my growth job to work on a health-tech idea full time. Still need a technical cofounder."},
    {"user_id": "user_8", "week": 5, "text": "Interviewing at a few startups. Want to work on infrastructure, not apps."},
    {"user_id": "user_10", "week": 4, "text": "Seeing lots of founders confused about SAFE notes and option pools. Writing a guide."},
    {"user_id": "user_11", "week": 2, "text": "Pre-seed round is 60% committed. Looking for a lead investor in climate."},
    {"user_id": "user_11", "week": 8, "text": "Signed a pilot with a recycling plant. Need an ops hire."},
    {"user_id": "user_12", "week": 6, "text": "Started a pilot with a hospital on clinical note summarisation."},
    {"user_id": "user_13", "week": 7, "text": "Marketplace hit 10k monthly orders. Hiring three ops and support managers."},
    {"user_id": "user_9", "week": 8, "text": "Starting a newsletter on early-stage fintech. Looking for founders to feature."},
]

MEETING_CONFIRMATIONS = [
    # Event 1
    {
        "user_a": "user_1",
        "user_b": "user_2",
        "event_id": "event_1",
        "user_a_confirmed": True,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_1",
        "user_b": "user_3",
        "event_id": "event_1",
        "user_a_confirmed": True,
        "user_b_confirmed": False
    },
    {
        "user_a": "user_2",
        "user_b": "user_5",
        "event_id": "event_1",
        "user_a_confirmed": True,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_2",
        "user_b": "user_6",
        "event_id": "event_1",
        "user_a_confirmed": False,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_3",
        "user_b": "user_7",
        "event_id": "event_1",
        "user_a_confirmed": True,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_5",
        "user_b": "user_10",
        "event_id": "event_1",
        "user_a_confirmed": True,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_6",
        "user_b": "user_11",
        "event_id": "event_1",
        "user_a_confirmed": True,
        "user_b_confirmed": False
    },

    # Event 2
    {
        "user_a": "user_1",
        "user_b": "user_3",
        "event_id": "event_2",
        "user_a_confirmed": True,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_1",
        "user_b": "user_4",
        "event_id": "event_2",
        "user_a_confirmed": True,
        "user_b_confirmed": False
    },
    {
        "user_a": "user_3",
        "user_b": "user_5",
        "event_id": "event_2",
        "user_a_confirmed": True,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_4",
        "user_b": "user_8",
        "event_id": "event_2",
        "user_a_confirmed": True,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_5",
        "user_b": "user_12",
        "event_id": "event_2",
        "user_a_confirmed": False,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_7",
        "user_b": "user_11",
        "event_id": "event_2",
        "user_a_confirmed": True,
        "user_b_confirmed": True
    },
    {
        "user_a": "user_8",
        "user_b": "user_13",
        "event_id": "event_2",
        "user_a_confirmed": True,
        "user_b_confirmed": False
    }
]


