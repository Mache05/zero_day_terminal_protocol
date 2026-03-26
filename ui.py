import sys
import time
import random

TYPE_SPEED = 0.015

ASCII_BANNER = r"""
███████╗███████╗██████╗  ██████╗       ██████╗  █████╗ ██╗   ██╗
╚══███╔╝██╔════╝██╔══██╗██╔═══██╗      ██╔══██╗██╔══██╗╚██╗ ██╔╝
  ███╔╝ █████╗  ██████╔╝██║   ██║█████╗██║  ██║███████║ ╚████╔╝
 ███╔╝  ██╔══╝  ██╔══██╗██║   ██║╚════╝██║  ██║██╔══██║  ╚██╔╝
███████╗███████╗██║  ██║╚██████╔╝      ██████╔╝██║  ██║   ██║
╚══════╝╚══════╝╚═╝  ╚═╝ ╚═════╝       ╚═════╝ ╚═╝  ╚═╝   ╚═╝
          TERMINAL PROTOCOL :: CYBER OPERATIONS SIM
"""

def type_print(text, speed=TYPE_SPEED, newline=True):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(speed)
    if newline:
        print()

def log(msg):
    type_print(f"[LOG] {msg}", speed=0.008)

def alert(msg):
    type_print(f"[ALERT] {msg}", speed=0.01)

def divider():
    print("-" * 72)

def show_banner():
    print(ASCII_BANNER)
    time.sleep(0.3)
    log("Bootstrapping secure shell...")
    fake_scan()
    log("Terminal ready.")

def fake_scan():
    steps = [
        "Initializing packet analyzer...",
        "Enumerating network interfaces...",
        "Fingerprinting remote nodes...",
        "Loading exploit signatures...",
        "Verifying defense matrix..."
    ]
    for s in steps:
        log(s)
        time.sleep(0.15)

def fake_alerts():
    pool = [
        "Inbound anomaly detected on port 443",
        "Suspicious auth attempts: 17",
        "SIEM correlation spike observed",
        "New IOC matched in threat feed",
        "Host isolation protocol pending",
        "TLS cert mismatch detected",
    ]
    for _ in range(random.randint(1, 2)):
        alert(random.choice(pool))
        time.sleep(0.1)

def print_stats(player):
    divider()
    print(f"ROLE: {player.role} | SKILL: {player.skill} | REP: {player.reputation} | "
          f"INTEGRITY: {player.system_integrity} | SCORE: {player.score}")
    divider()