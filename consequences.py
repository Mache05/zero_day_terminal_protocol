from ui import log, alert

def apply_consequence(player, mission, outcome_type):
    outcomes = mission["outcomes"][outcome_type]
    delta = outcomes["delta"]
    narrative = outcomes["text"]

    if outcome_type == "success":
        log(narrative)
    elif outcome_type == "partial":
        alert(narrative)
    else:
        alert(narrative)

    player.apply_delta(
        skill=delta.get("skill", 0),
        reputation=delta.get("reputation", 0),
        integrity=delta.get("system_integrity", 0),
        score=delta.get("score", 0),
    )

    player.history.append({
        "mission_id": mission["id"],
        "title": mission["title"],
        "result": outcome_type
    })

    if outcome_type == "critical" and mission.get("critical_game_over", False):
        return "game_over"
    return "continue"