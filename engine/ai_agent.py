
# FESTIQ - Autonomous AI Decision Agent

def choose_action(state, crisis):

    budget = state["budget"]
    hype = state["crowd_hype"]
    energy = state["team_energy"]

    actions = {
        "Sponsor Withdrawal": {
            "name": "Emergency Sponsor Outreach",
            "reason": "Finding replacement sponsorship to recover event funds.",
            "budget_delta": 40000,
            "crowd_hype": 5,
            "team_energy": -2
        },

        "Stage Equipment Failure": {
            "name": "Emergency Stage Repair",
            "reason": "Repairing critical stage equipment immediately.",
            "budget_delta": -25000,
            "crowd_hype": 8,
            "team_energy": -2
        },

        "Sudden Rain": {
            "name": "Weather Protection Setup",
            "reason": "Setting up rain protection for the event.",
            "budget_delta": -15000,
            "crowd_hype": 10,
            "team_energy": -1
        },

        "Slow Ticket Sales": {
            "name": "Targeted Ticket Marketing",
            "reason": "Launching a promotional campaign to improve ticket sales.",
            "budget_delta": 15000,
            "crowd_hype": 10,
            "team_energy": -1
        },

        "Celebrity Cancellation": {
            "name": "Replacement Performer",
            "reason": "Arranging an alternative performer to maintain audience interest.",
            "budget_delta": -25000,
            "crowd_hype": 12,
            "team_energy": -2
        },

        "Food Supplier Failure": {
            "name": "Emergency Food Supplier",
            "reason": "Hiring an alternative food supplier.",
            "budget_delta": -15000,
            "crowd_hype": 8,
            "team_energy": -1
        },

        "Volunteer Shortage": {
            "name": "Recruit Emergency Volunteers",
            "reason": "Recruiting additional volunteers to reduce team workload.",
            "budget_delta": -10000,
            "crowd_hype": 2,
            "team_energy": 15
        },

        "Social Media Controversy": {
            "name": "Public Relations Campaign",
            "reason": "Responding to negative publicity and restoring public trust.",
            "budget_delta": -8000,
            "crowd_hype": 12,
            "team_energy": -1
        },

        "Electricity Failure": {
            "name": "Activate Backup Generator",
            "reason": "Activating backup power to restore operations.",
            "budget_delta": -20000,
            "crowd_hype": 8,
            "team_energy": -2
        },

        "Security Emergency": {
            "name": "Deploy Additional Security",
            "reason": "Improving event security and protecting attendees.",
            "budget_delta": -20000,
            "crowd_hype": 5,
            "team_energy": 5
        }
    }

    # Priority 1: Protect team energy
    if energy <= 30:
        selected = {
            "name": "Emergency Team Recovery",
            "reason": "Team energy is critically low. Prioritizing staff recovery.",
            "budget_delta": -8000,
            "crowd_hype": -2,
            "team_energy": 15
        }

    # Priority 2: Recover crowd hype
    elif hype <= 30:
        selected = {
            "name": "Crowd Engagement Campaign",
            "reason": "Crowd hype is critically low. Increasing audience engagement.",
            "budget_delta": -12000,
            "crowd_hype": 15,
            "team_energy": -2
        }

    # Priority 3: Respond to the current crisis
    else:
        selected = actions[crisis["name"]]

    # Check whether the selected action is financially safe
    projected_budget = (
        budget + crisis["budget"] + selected["budget_delta"]
    )

    # If unaffordable, select a survival strategy
    if projected_budget < 0:

        selected = {
            "name": "Emergency Fundraising",
            "reason": "Insufficient funds. Raising emergency financial support.",
            "budget_delta": 100000,
            "crowd_hype": -8,
            "team_energy": -5
        }

    return selected
