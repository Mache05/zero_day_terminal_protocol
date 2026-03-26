from player import Player
from missions import load_missions, get_missions_for_role, run_single_mission, run_final_mission
from ui import show_banner, type_print, log, alert, print_stats, divider

def choose_role():
    type_print("Choose your role:")
    print("  1. Hacker")
    print("  2. Defender")
    while True:
        pick = input("Enter 1 or 2: ").strip()
        if pick == "1":
            return "Hacker"
        if pick == "2":
            return "Defender"
        alert("Invalid choice. Please enter 1 or 2.")

def intro_story(role):
    divider()
    if role.lower() == "hacker":
        log("You are a gray-hat operative recruited to breach criminal infrastructure.")
        log("Your mission: infiltrate, expose, and neutralize threat actors before they strike.")
    else:
        log("You are incident commander for the Sentinel Blue Team.")
        log("Your mission: detect, contain, and eradicate coordinated cyber attacks.")
    divider()

def play_once():
    show_banner()
    role = choose_role()
    player = Player(role=role)
    intro_story(role)

    missions = load_missions()
    role_missions = get_missions_for_role(missions, role)

    if not role_missions:
        alert("No missions found for this role.")
        return

    *regular, final = role_missions

    for mission in regular:
        print_stats(player)
        status = run_single_mission(player, mission)
        if status == "game_over":
            alert("Mission critical failure. Operation terminated.")
            print_stats(player)
            return

        if player.system_integrity <= 0:
            alert("System integrity collapsed to 0. You have been locked out.")
            print_stats(player)
            return

    print_stats(player)
    ending = run_final_mission(player, final)
    divider()
    if ending == "good":
        type_print("ENDING: GOOD — The grid survives. Your name becomes legend.")
    elif ending == "partial":
        type_print("ENDING: PARTIAL — Catastrophe reduced, but scars remain.")
    else:
        type_print("ENDING: BAD — Cascading failure. Darkness spreads.")
    print_stats(player)

def run_game():
    while True:
        play_once()
        again = input("\nReplay Zero-Day: Terminal Protocol? (y/n): ").strip().lower()
        if again != "y":
            type_print("Session closed. Stay vigilant, operator.")
            break