import json
from pathlib import Path
from ui import type_print, log, alert, fake_alerts, divider
from consequences import apply_consequence

DATA_FILE = Path("data/missions.json")

def load_missions():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["missions"]

def get_missions_for_role(missions, role):
    role = role.lower()
    return [m for m in missions if role in [r.lower() for r in m.get("roles", ["hacker", "defender"])]]

def run_single_mission(player, mission):
    divider()
    type_print(f"MISSION {mission['id']:02d}: {mission['title']}", speed=0.01)
    log(mission["briefing"])
    fake_alerts()
    print()

    options = mission["options"]
    for idx, opt in enumerate(options, start=1):
        print(f"  {idx}. {opt}")

    choice = None
    while choice is None:
        raw = input("\nSelect option #: ").strip()
        if raw.isdigit():
            value = int(raw)
            if 1 <= value <= len(options):
                choice = value
                break
        alert("Invalid input. Enter a valid option number.")

    if choice in mission.get("critical_mistakes", []):
        result = "critical"
    elif choice == mission["correct_option"]:
        result = "success"
    else:
        result = "partial"

    status = apply_consequence(player, mission, result)
    return status

def run_final_mission(player, mission):
    divider()
    type_print("FINAL OPERATION: BLACK SKY PROTOCOL", speed=0.012)
    alert("Global infrastructure at risk. One sequence decides all.")
    log(mission["briefing"])
    print()

    for idx, opt in enumerate(mission["options"], start=1):
        print(f"  {idx}. {opt}")

    choice = None
    while choice is None:
        raw = input("\nFinal decision #: ").strip()
        if raw.isdigit():
            value = int(raw)
            if 1 <= value <= len(mission["options"]):
                choice = value
                break
        alert("Invalid final choice.")

    good_threshold = (player.skill >= 20 and player.reputation >= 8 and player.system_integrity >= 45 and player.score >= 350)
    partial_threshold = (player.skill >= 12 and player.system_integrity >= 20 and player.score >= 220)

    if choice == mission["correct_option"] and good_threshold:
        ending = "good"
    elif choice in mission.get("critical_mistakes", []):
        ending = "bad"
    elif partial_threshold:
        ending = "partial"
    else:
        ending = "bad"

    ending_payload = mission["endings"][ending]
    if ending == "good":
        log(ending_payload["text"])
        player.victory_flag = True
        player.apply_delta(**ending_payload["delta"])
    elif ending == "partial":
        alert(ending_payload["text"])
        player.victory_flag = False
        player.apply_delta(**ending_payload["delta"])
    else:
        alert(ending_payload["text"])
        player.victory_flag = False
        player.apply_delta(**ending_payload["delta"])

    return ending