
import random

CRISES = [
    {
        "name": "Sponsor Withdrawal",
        "description": "Main sponsor withdraws.",
        "budget": -100000,
        "crowd_hype": 0,
        "team_energy": -5
    },
    {
        "name": "Stage Equipment Failure",
        "description": "Stage equipment stops working.",
        "budget": -50000,
        "crowd_hype": -10,
        "team_energy": -5
    },
    {
        "name": "Sudden Rain",
        "description": "Unexpected heavy rain.",
        "budget": -20000,
        "crowd_hype": -15,
        "team_energy": -5
    },
    {
        "name": "Slow Ticket Sales",
        "description": "Ticket sales are very low.",
        "budget": -40000,
        "crowd_hype": -10,
        "team_energy": 0
    },
    {
        "name": "Celebrity Cancellation",
        "description": "Invited celebrity cancels.",
        "budget": -30000,
        "crowd_hype": -20,
        "team_energy": -5
    },
    {
        "name": "Food Supplier Failure",
        "description": "Food supplier fails to deliver.",
        "budget": -25000,
        "crowd_hype": -10,
        "team_energy": -10
    },
    {
        "name": "Volunteer Shortage",
        "description": "Volunteers become unavailable.",
        "budget": -10000,
        "crowd_hype": -5,
        "team_energy": -20
    },
    {
        "name": "Social Media Controversy",
        "description": "Negative posts spread online.",
        "budget": 0,
        "crowd_hype": -20,
        "team_energy": -5
    },
    {
        "name": "Electricity Failure",
        "description": "Power outage interrupts preparations.",
        "budget": -35000,
        "crowd_hype": -10,
        "team_energy": -10
    },
    {
        "name": "Security Emergency",
        "description": "Unexpected security issue.",
        "budget": -30000,
        "crowd_hype": -10,
        "team_energy": -15
    }
]


def generate_crisis():
    return random.choice(CRISES)
