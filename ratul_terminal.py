#!/usr/bin/env python3
"""RATUL HOSSAIN | Cyber Terminal v4.0 (standard library only)"""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import textwrap
import time
import urllib.request
import webbrowser

# theme: (primary, border, accent)
THEMES = {
    "Matrix": ("\033[92m", "\033[32m", "\033[96m"),
    "Ocean":  ("\033[96m", "\033[34m", "\033[94m"),
    "Sunset": ("\033[93m", "\033[35m", "\033[91m"),
}
W, DIM, B, X, R = "\033[97m", "\033[90m", "\033[1m", "\033[0m", "\033[91m"

LOGO = [
    r" ___  __ _____ _  _ _     _  _  __    __   __   __  _ __  _ ",
    r"| _ \/  \_   _| || | |   | || |/__\ /' _//' _/ /  \| |  \| |",
    r"| v / /\ || | | \/ | |_  | >< | \/ |`._`.`._`.| /\ | | | ' |",
    r"|_|_\_||_||_|  \__/|___| |_||_|\__/ |___/|___/|_||_|_|_|\__|",
]

CONFIG = os.path.expanduser("~/.portfolio.json")

DEFAULTS = {
    "name": "Ratul Hossain",
    "github": "ratulhossain3929",
    "role": "Student & Tech Enthusiast",
    "focus": "Cybersecurity & Web Dev",
    "location": "Dhaka, Bangladesh",
    "status": "Open to Collaborate",
    "about": (
        "I'm a student deeply passionate about cybersecurity, Linux "
        "systems and modern web development. I enjoy exploring how "
        "systems work and building clean web tools."
    ),
    "motto": "Always learning, always building.",
    "loves": ["Cybersecurity", "Linux & Termux", "Web Development",
              "Problem Solving"],
    "skills": [["HTML / CSS", 90], ["Python", 85], ["Linux / Termux", 85],
               ["Git / GitHub", 80], ["JavaScript", 75], ["PHP", 70]],
    "links": [
        ["YouTube", "https://youtube.com/@ratulhossainbd01"],
        ["Facebook", "https://facebook.com/ratulhossainbd3929"],
        ["Website", "http://www.ratulhossain.cyou"],
        ["Blogger", "https://ratulhossainbd.blogspot.com"],
        ["GitHub", "https://github.com/ratulhossain3929"],
    ],
    "theme": "Matrix",
}


def load_config():
    data = json.loads(json.dumps(DEFAULTS))
    try:
        with open(CONFIG, encoding="utf-8") as f:
            data.update(json.load(f))
    except (OSError, ValueError):
        pass
    return data


cfg = load_config()


def save_config():
    try:
        with open(CONFIG, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
    except OSError:
        print(f"{R}Could not save settings.{X}")


def edit(key, label):
    value = input(f"  {W}{label} [{cfg[key][:30]}]: ").strip()
    if value:
        cfg[key] = value


def edit_profile():
    print(f"\n  {DIM}Press Enter to keep the current value.{X}")
    for key, label in [("name", "Name"), ("github", "GitHub username"),
                       ("role", "Role"), ("focus", "Focus"),
                       ("location", "Location"), ("status", "Status")]:
        edit(key, label)


def edit_about():
    print(f"\n  {DIM}Press Enter to keep the current value.{X}")
    edit("about", "About you")
    edit("motto", "Motto")
    raw = input(f"  {W}Interests (comma separated): ").strip()
    if raw:
        cfg["loves"] = [x.strip() for x in raw.split(",") if x.strip()]


def edit_skills():
    print(f"\n  {DIM}Format: Python:85, HTML:90  (Enter = keep){X}")
    skills = []
    for part in input(f"  {W}Skills: ").split(","):
        name, _, level = part.partition(":")
        level = level.strip().rstrip("%")
        if name.strip() and level.isdecimal():
            skills.append([name.strip(), min(100, int(level))])
    if skills:
        cfg["skills"] = skills


def edit_links():
    print(f"\n  {DIM}Enter = keep, - = remove{X}")
    links = []
    for name, url in cfg["links"]:
        value = input(f"  {W}{name} URL: ").strip() or url
        if value != "-":
            links.append([name, value if "://" in value else "https://" + value])
    name = input(f"  {W}New link name (Enter to skip): ").strip()
    url = input(f"  {W}New link URL: ").strip() if name else ""
    if url:
        links.append([name, url if "://" in url else "https://" + url])
    cfg["links"] = links


def customize():
    options = [("Name & Profile", edit_profile), ("About & Motto", edit_about),
               ("Skills", edit_skills), ("Social Links", edit_links)]
    while True:
        header("CUSTOMIZE")
        top("MAKE IT YOURS")
        for i, (title, _) in enumerate(options, 1):
            line(f"  {color(0)}[{i}] {W}{title}")
        line(f"  {R}[9] {W}Reset to default")
        line(f"  {R}[0] {W}Back")
        bottom()
        choice = ask("custom")
        if choice == "0":
            return
        if choice == "9" and ask("reset? y/n") == "y":
            cfg.clear()
            cfg.update(json.loads(json.dumps(DEFAULTS)))
        elif choice in ("1", "2", "3", "4"):
            options[int(choice) - 1][1]()
        else:
            continue
        save_config()


def logo_rows():
    name = cfg["name"]
    if name == DEFAULTS["name"]:
        if width() >= 62:
            return LOGO
        return [r[:25] for r in LOGO] + [r[25:] for r in LOGO]
    if shutil.which("figlet"):
        out = subprocess.run(["figlet", "-w", str(width()), name],
                             capture_output=True, text=True, check=False).stdout
        rows = [r for r in out.splitlines() if r.strip()]
        if rows:
            return rows
    return [name.upper()]


ANSI_RE = re.compile(r"\033\[[0-9;]*m")


def color(i):
    return THEMES.get(cfg["theme"], THEMES["Matrix"])[i]


def width():
    cols = shutil.get_terminal_size((64, 24)).columns
    return max(34, min(cols - 2, 66))


def vlen(text):
    return len(ANSI_RE.sub("", text))


def clip(text, size):
    """Cut long text so the box border never breaks."""
    if vlen(text) <= size:
        return text
    return ANSI_RE.sub("", text)[:size - 1] + "…"


def top(title=""):
    tag = f" {B}{color(2)}{title}{X}{color(1)} " if title else ""
    rest = width() - 4 - vlen(tag)
    print(f"{color(1)}╭──{tag}{'─' * max(0, rest)}╮{X}")


def line(text="", center=False):
    size = width() - 4
    text = clip(text, size)
    space = size - vlen(text)
    left = space // 2 if center else 0
    edge = f"{color(1)}│{X}"
    print(f"{edge} {' ' * left}{text}{X}{' ' * (space - left)} {edge}")


def mid():
    print(f"{color(1)}├{'─' * (width() - 2)}┤{X}")


def bottom():
    print(f"{color(1)}╰{'─' * (width() - 2)}╯{X}")


def clear():
    print("\033[2J\033[H", end="")


def center(text):
    print(" " * max(0, (width() - vlen(text)) // 2) + text)


def header(section):
    clear()
    print()
    rows = logo_rows()
    size = max(len(s) for s in rows)
    pad = " " * max(0, (width() - size) // 2)
    for row in rows:
        print(f"{pad}{B}{gradient(row)}")
    center(f"{color(2)}CYBER TERMINAL v4.0 • @{cfg['github']}{X}")
    print()
    top()
    clock = time.strftime("%I:%M %p")
    line(f"{color(0)}● ONLINE{X} {DIM}│{X} {W}{clock}{X} {DIM}│{X} {section}", center=True)
    bottom()


def ask(path="~"):
    print(f"\n  {color(0)}┌─[{color(2)}{cfg['github'][:12]}@cyber{color(0)}]─[{W}{path}{color(0)}]")
    return input(f"  └─▶ {W}").strip().lower()


def pause():
    input(f"\n  {DIM}» Press [Enter] to return...{X}")


def open_url(url):
    if "com.termux" in os.environ.get("PREFIX", ""):
        if shutil.which("termux-open-url"):
            subprocess.run(["termux-open-url", url], check=False)
        else:
            subprocess.run(
                ["am", "start", "-a", "android.intent.action.VIEW", "-d", url],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        return True
    return webbrowser.open(url)


def boot():
    clear()
    for _ in range(12):
        rain = "".join(random.choice("01<>/{}#$ ") for _ in range(width()))
        print(f"{color(1)}{rain}{X}")
        time.sleep(0.04)
    clear()
    print("\n")
    size = width() - 14
    for pct in range(0, 101, 4):
        filled = size * pct // 100
        bar = "█" * filled + "░" * (size - filled)
        print(f"\r  {color(0)}{bar} {W}{pct:>3}%{X}", end="", flush=True)
        time.sleep(0.03)
    print(f"\n\n  {color(2)}", end="")
    for ch in "Access granted. Welcome!":
        print(ch, end="", flush=True)
        time.sleep(0.03)
    print(X)
    time.sleep(0.5)


def show_profile():
    header("PROFILE")
    top("IDENTITY CARD")
    line()
    for key in ("name", "github", "role", "focus", "location", "status"):
        label, value = key.upper(), cfg[key]
        line(f" {color(2)}{label:<9}{DIM}: {W}{value}")
    line()
    bottom()
    pause()


def c(n):
    """256-color text."""
    return f"\033[38;5;{n}m"


RAINBOW = [51, 45, 39, 99, 171, 205]


def gradient(text):
    size = max(1, len(text))
    return "".join(c(RAINBOW[i * len(RAINBOW) // size]) + ch
                   for i, ch in enumerate(text)) + X


def card(title, tone, rows):
    inner = width() - 2
    label = f" {title} "
    print(f"{c(tone)}╭─{B}{label}{X}{c(tone)}{'─' * (inner - 1 - len(label))}╮{X}")
    for row in rows:
        row = clip(row, inner - 2)
        gap = " " * (inner - 2 - vlen(row))
        print(f"{c(tone)}│{X} {row}{X}{gap} {c(tone)}│{X}")
    print(f"{c(tone)}╰{'─' * inner}╯{X}")


def show_about():
    header("ABOUT")
    print()
    center(B + gradient(clip(" ".join(cfg["name"].upper()), width())))
    center(f"{c(250)}{clip(cfg["role"] + " • " + cfg["location"], width())}")
    print()
    card("WHO AM I", 51,
         [W + row for row in textwrap.wrap(cfg["about"], width() - 4)])
    card("WHAT I LOVE", 171, [
        f"{c(RAINBOW[i % 6])}▶ {W}{item}" for i, item in enumerate(cfg["loves"])])
    card("MOTTO", 220, [f"{c(229)}\"{cfg['motto']}\""])
    pause()

def show_skills():
    header("SKILLS")
    top("TECH STACK")
    line()
    size = min(20, width() - 27)
    for skill, level in cfg["skills"]:
        filled = size * level // 100
        bar = f"{color(0)}{'▰' * filled}{DIM}{'▱' * (size - filled)}"
        line(f" {W}{clip(skill, 15):<15}{bar} {color(2)}{level}%")
    line()
    bottom()
    pause()


def show_projects():
    header("PROJECTS")
    print(f"\n  {DIM}Loading from GitHub...{X}")
    api = f"https://api.github.com/users/{cfg['github']}/repos?sort=updated&per_page=6"
    repos, error = [], ""
    try:
        with urllib.request.urlopen(api, timeout=8) as res:
            repos = json.load(res)
    except (OSError, ValueError):
        error = "Could not reach GitHub. Try again later."
    header("PROJECTS")
    top("LATEST REPOSITORIES")
    line()
    for repo in repos:
        lang = repo.get("language") or "-"
        line(f" {color(0)}◆ {B}{W}{repo['name']}{X} {DIM}[{lang}] ★{repo['stargazers_count']}")
        if repo.get("description"):
            line(f"   {DIM}{repo['description']}")
    if not repos:
        line(f" {R}{error}" if error else " No public repositories yet.")
    line()
    bottom()
    pause()


def show_links():
    message = ""
    while True:
        header("CONNECT")
        top("SOCIAL GATEWAY")
        line()
        for i, (name, url) in enumerate(cfg["links"], 1):
            short = url.split("//")[1].replace("www.", "")
            line(f" {color(0)}[{i}] {W}{name:<9}{DIM}{short}")
        mid()
        line(f" {R}[0] {W}Back")
        bottom()
        if message:
            print(f"\n  {message}")
        choice = ask("connect")
        if choice == "0":
            return
        if choice.isdigit() and 1 <= int(choice) <= len(cfg["links"]):
            name, url = cfg["links"][int(choice) - 1]
            if open_url(url):
                message = f"{color(0)}[✓] Opening {name}...{X}"
            else:
                message = f"{W}Open manually: {url}{X}"
        else:
            message = f"{R}[!] Choose 0-{len(cfg["links"])}{X}"


def change_theme():
    names = list(THEMES)
    current = cfg["theme"] if cfg["theme"] in names else names[0]
    cfg["theme"] = names[(names.index(current) + 1) % len(names)]
    save_config()


def main_menu():
    menu = [
        ("Profile", show_profile),
        ("About Me", show_about),
        ("Skills", show_skills),
        ("Projects (GitHub)", show_projects),
        ("Social Links", show_links),
        ("Change Theme", change_theme),
        ("Customize (your name)", customize),
    ]
    message = ""
    while True:
        header("MAIN MENU")
        top("COMMAND CENTER")
        line()
        for i, (title, _) in enumerate(menu, 1):
            extra = f" {DIM}({cfg['theme']})" if title == "Change Theme" else ""
            line(f"  {color(0)}[{i}] {W}{title}{extra}")
        mid()
        line(f"  {R}[0] {W}Exit")
        bottom()
        if message:
            print(f"\n  {message}")
            message = ""
        choice = ask()
        if choice in ("0", "exit", "q"):
            break
        if choice.isdigit() and 1 <= int(choice) <= len(menu):
            menu[int(choice) - 1][1]()
        else:
            message = f"{R}[!] Unknown command. Use 0-{len(menu)}{X}"
    clear()
    print()
    top("SESSION CLOSED")
    line(f"{color(0)}Thanks for visiting!", center=True)
    bottom()


def main():
    os.system("")  # enables ANSI colors on Windows
    try:
        boot()
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print(f"\n\n  {W}Goodbye!{X}\n")


if __name__ == "__main__":
    main()
