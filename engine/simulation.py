
from engine.crisis_generator import generate_crisis
from engine.ai_agent import choose_action


def create_initial_state():

    return {
        "budget": 500000,
        "crowd_hype": 85,
        "team_energy": 90,
        "days_left": 15,
        "status": "Running",
        "history": []
    }


def advance_day(state):

    if state["status"] != "Running":
        return state

    # Step 1: Daily resource consumption
    state["budget"] -= 10000
    state["crowd_hype"] -= 1
    state["team_energy"] -= 2

    # Step 2: Generate unexpected crisis
    crisis = generate_crisis()

    # Step 3: AI analyzes the situation
    ai_action = choose_action(state, crisis)

    # Step 4: Apply crisis impact
    state["budget"] += crisis["budget"]
    state["crowd_hype"] += crisis["crowd_hype"]
    state["team_energy"] += crisis["team_energy"]

    # Step 5: Apply AI response
    state["budget"] += ai_action["budget_delta"]
    state["crowd_hype"] += ai_action["crowd_hype"]
    state["team_energy"] += ai_action["team_energy"]

    # Step 6: Keep metrics within limits
    state["budget"] = max(0, state["budget"])

    state["crowd_hype"] = max(
        0, min(100, state["crowd_hype"])
    )

    state["team_energy"] = max(
        0, min(100, state["team_energy"])
    )

    # Step 7: Update countdown
    state["days_left"] -= 1

    # Step 8: Check game status
    if state["budget"] <= 0:
        state["status"] = "Bankrupt"

    elif state["team_energy"] <= 0:
        state["status"] = "Burnout"

    elif state["days_left"] <= 0:
        state["status"] = "Completed"

    # Step 9: Save complete activity history
    state["history"].append({

        "days_left": state["days_left"],

        "budget": state["budget"],

        "crowd_hype": state["crowd_hype"],

        "team_energy": state["team_energy"],

        "crisis": crisis["name"],

        "crisis_description": crisis["description"],

        "ai_action": ai_action["name"],

        "ai_reason": ai_action["reason"]

    })

    return state
