"""WG21 stamp card popup: mock data until the campaign is finalized.

Preview on the homepage with ?stamp_card=intro|progress|complete.
"""

from django.urls import reverse

STAMP_CARD_STATES = ("intro", "progress", "complete")

DAYS_REQUIRED = 3


def _stamps(earned):
    return [i < earned for i in range(DAYS_REQUIRED)]


def mock_stamp_card(state, next_url="/"):
    if state not in STAMP_CARD_STATES:
        return None

    days = DAYS_REQUIRED if state == "complete" else 1
    stickers = DAYS_REQUIRED if state == "complete" else 0
    remaining = DAYS_REQUIRED - days

    if state == "complete":
        tshirt_caption = ["All 3 stickers collected."]
    else:
        tshirt_caption = [
            f"{remaining} days remaining before your first stamp.",
            "Earn 3 stickers to get a T-shirt.",
        ]

    return {
        "state": state,
        "day": days,
        "days_required": DAYS_REQUIRED,
        "week_label": "Dec 6\u00a0\u2013 12, 2026",
        "ends_label": "Saturday, February 13, 2027",
        "meeting": {
            "city": "Istanbul",
            "dates": "March 15 to 20, 2027",
            "url": "#",
        },
        "rows": [
            {
                "title": "Sticker",
                "caption": [f"Sign in on {DAYS_REQUIRED} days this week"],
                "stamps": _stamps(days),
            },
            {
                "title": "T-Shirt",
                "caption": tshirt_caption,
                "stamps": _stamps(stickers),
            },
        ],
        "sign_in_url": f"{reverse('account_login')}?next={next_url}",
        "terms_url": "#",
    }
