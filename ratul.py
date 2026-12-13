import os
import re
import shutil
import subprocess
import sys
import time
import webbrowser

# ==========================================
# RATUL HOSSAIN | CYBER TERMINAL v3.0
# ==========================================

# ANSI Color Palette
G = "\033[92m"      # Neon Green
DG = "\033[32m"     # Dark Green
C = "\033[96m"      # Cyan
Y = "\033[93m"      # Yellow
R = "\033[91m"      # Red
W = "\033[97m"      # Bright White
DIM = "\033[90m"    # Muted Gray
B = "\033[1m"       # Bold
X = "\033[0m"       # Reset

# Responsive Width (Fits Termux & Desktop cleanly)
TERM_COLS = shutil.get_terminal_size((64, 24)).columns
WIDTH = max(46, min(TERM_COLS - 2, 66))
INNER = WIDTH - 2

LOGO = [
    " ____        _       _   _   _                 _ ",
    "|  _ \\ __ _ | |_   _| | | | | | ___  ___  ___| |",
    "| |_) / _` || | | | | | | |_| |/ _ \\/ __|/ _ \\ |",
    "|  _ < (_| || | |_| | | |  _  | (_) \\__ \\  __/_|",
    "|_| \\_\\__,_|_|\\__,_|_| |_| |_|\\___/|___/\\___(_)",
]

LINKS = {
    "1": ("YouTube",  "youtube.com/@ratulhossainbd01",     "https://youtube.com/@ratulhossainbd01"),
    "2": ("Facebook", "facebook.com/ratulhossainbd3929", "https://facebook.com/ratulhossainbd3929"),
    "3": ("Website",  "ratulhossain.cyou",               "http://www.ratulhossain.cyou"),
    "4": ("Blogger",  "ratulhossainbd.blogspot.com",     "https://ratulhossainbd.blogspot.com"),
    "5": ("GitHub",   "github.com/ratulhossain3929",     "https://github.com/ratulhossain3929"),
}

SKILLS = [
    ("HTML / CSS",     90),
    ("Python",         85),
    ("Linux / Termux", 85),
    ("JavaScript",     75),
    ("PHP",            70),
    ("Git / GitHub",   80),
]

ANSI_RE = re.compile(r"\033\[[0-9;]*m")


def visible_len(text):
    return len(ANSI_RE.sub("", text))


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def box_top(title=""):
    if title:
        tag = f" {B}{C}{title}{X}{DG} "
        rem = INNER - visible_len(tag) - 2
        print(f"{DG}╭──{tag}{'─' * max(0, rem)}╮{X}")
    else:
        print(f"{DG}╭{'─' * INNER}╮{X}")


def box_mid():
    print(f"{DG}├{'─' * INNER}┤{X}")


def box_bottom():
    print(f"{DG}╰{'─' * INNER}╯{X}")


def box_line(text="", align="left"):
    vlen = visible_len(text)
    space = max(0, INNER - 2 - vlen)
    if align == "center":
        left_pad = space // 2
        right_pad = space - left_pad
        content = f"{' ' * left_pad}{text}{' ' * right_pad}"
    else:
        content = f"{text}{' ' * space}"
    print(f"{DG}│{X} {content} {DG}│{X}")


def render_header(section_name="DASHBOARD"):
    clear()
    print()
    if WIDTH >= 52:
        for line in LOGO:
            pad = max(0, (WIDTH - len(line)) // 2)
            print(f"{' ' * pad}{G}{B}{line}{X}")
    else:
        # Compact title for narrow mobile screens
        title = "RATUL HOSSAIN"
        pad = max(0, (WIDTH - len(title)) // 2)
        print(f"{' ' * pad}{G}{B}{title}{X}")

    subtitle = "CYBER TERMINAL v3.0  •  @ratulhossain3929"
    sub_pad = max(0, (WIDTH - len(subtitle)) // 2)
    print(f"{' ' * sub_pad}{C}{subtitle}{X}\n")

    # Status Bar
    box_top()
    status = f"{G}● ONLINE{X}  {DIM}│{X}  {W}Dhaka, BD{X}  {DIM}│{X}  {Y}{section_name}{X}"
    box_line(status, align="center")
    box_bottom()


def pause(msg="Press [Enter] to return..."):
    print()
    input(f"  {DIM}» {W}{msg}{X}")


def open_url(url):
    """Works on Desktop (Windows/Linux/Mac) and Android Termux."""
    if "com.termux" in os.environ.get("PREFIX", ""):
        if shutil.which("termux-open-url"):
            subprocess.run(["termux-open-url", url], check=False)
            return
        subprocess.run(
            ["am", "start", "--user", "0", "-a", "android.intent.action.VIEW", "-d", url],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
        return
    webbrowser.open(url)


def boot():
    clear()
    print("\n")
    box_top("SYSTEM BOOT")
    box_line()
    steps = [
        "Loading kernel modules...",
        "Mounting user profile [@ratulhossain3929]...",
        "Establishing encrypted social gateways...",
        "Cyber Terminal v3.0 ready.",
    ]
    bar_width = min(24, INNER - 14)

    for idx, step in enumerate(steps, 1):
        pct = int((idx / len(steps)) * 100)
        filled = int((idx / len(steps)) * bar_width)
        bar = f"{G}{'█' * filled}{DIM}{'░' * (bar_width - filled)}{X}"
        sys.stdout.write(f"\r  {C}[{bar}{C}] {W}{pct:>3}%{X}  {DIM}{step:<36}{X}")
        sys.stdout.flush()
        time.sleep(0.28)

    print("\n")
    box_bottom()
    time.sleep(0.35)


def show_profile():
    render_header("USER PROFILE")
    box_top("IDENTITY CARD")
    box_line()
    fields = [
        ("NAME",     "Ratul Hossain"),
        ("HANDLE",   "@ratulhossain3929"),
        ("ROLE",     "Student & Tech Enthusiast"),
        ("FOCUS",    "Cybersecurity & Web Development"),
        ("LOCATION", "Dhaka, Bangladesh"),
        ("STATUS",   f"{G}Open to Learn & Collaborate{X}"),
    ]
    for label, value in fields:
        box_line(f"  {C}{label:<9}{DIM}:{X} {W}{value}{X}")
    box_line()
    box_bottom()
    pause()


def show_socials():
    feedback = ""
    while True:
        render_header("SOCIAL GATEWAY")
        box_top("CONNECT WITH RATUL")
        box_line()
        for key, (name, handle, _) in LINKS.items():
            box_line(f"  {G}[{key}]{X} {B}{W}{name:<10}{X} {DIM}→ {C}{handle}{X}")
        box_mid()
        box_line(f"  {Y}[0]{X} {W}Back to Main Menu{X}")
        box_bottom()

        if feedback:
            print(f"\n  {feedback}")
            feedback = ""

        choice = input(f"\n  {G}┌─[{C}ratul@cyber{G}]─[{Y}socials{G}]\n  └─▶ {W}").strip()

        if choice == "0":
            break
        elif choice in LINKS:
            name, _, url = LINKS[choice]
            print(f"\n  {G}[✓] Launching {B}{name}{X}{G} in browser...{X}")
            open_url(url)
            time.sleep(0.9)
            feedback = f"{G}[✓] Opened {name} successfully.{X}"
        else:
            feedback = f"{R}[!] Invalid option '{choice}'. Choose 0-5.{X}"


def show_about():
    render_header("ABOUT ME")
    box_top("BIOGRAPHY")
    box_line()
    bio_lines = [
        f"Hi, I'm {B}{G}Ratul Hossain{X}{W} — a student deeply",
        "passionate about cybersecurity, Linux systems,",
        "and modern web development.",
        "",
        "I enjoy exploring how systems work under the",
        "hood, building clean web tools, and sharpening",
        "my problem-solving skills every single day.",
    ]
    for line in bio_lines:
        box_line(f"  {W}{line}{X}")
    box_line()
    box_mid()
    box_line(f"  {C}Motto:{X} {DIM}\"Always learning, always building.\"{X}")
    box_bottom()
    pause()


def show_stack():
    render_header("TECH STACK")
    box_top("SKILLS & TOOLS")
    box_line()
    bar_len = 14
    for skill, level in SKILLS:
        filled = int((level / 100) * bar_len)
        bar = f"{G}{'▰' * filled}{DIM}{'▱' * (bar_len - filled)}{X}"
        box_line(f"  {W}{skill:<15}{X} {bar}  {C}{level}%{X}")
    box_line()
    box_bottom()
    pause()


def main_menu():
    feedback = ""
    while True:
        render_header("MAIN MENU")
        box_top("COMMAND CENTER")
        box_line()
        menu_items = [
            ("1", G, "User Profile",       "Identity & location details"),
            ("2", C, "Social Connections", "YouTube, GitHub, Facebook & more"),
            ("3", G, "About Me",           "Background & interests"),
            ("4", C, "Technology Stack",   "Languages, OS & tools"),
        ]
        for key, color, title, desc in menu_items:
            box_line(f"  {color}[{key}]{X} {B}{W}{title:<19}{X} {DIM}• {desc}{X}")

        box_mid()
        box_line(f"  {R}[0]{X} {W}Exit Terminal{X}")
        box_bottom()

        if feedback:
            print(f"\n  {feedback}")
            feedback = ""

        choice = input(f"\n  {G}┌─[{C}ratul@cyber{G}]─[{W}~{G}]\n  └─▶ {W}").strip()

        if choice == "1":
            show_profile()
        elif choice == "2":
            show_socials()
        elif choice == "3":
            show_about()
        elif choice == "4":
            show_stack()
        elif choice == "0":
            clear()
            print()
            box_top("SESSION CLOSED")
            box_line(f"{G}Thank you for visiting Ratul Hossain's Terminal!{X}", align="center")
            box_line(f"{DIM}Connection terminated safely.{X}", align="center")
            box_bottom()
            print()
            break
        else:
            feedback = f"{R}[!] Unknown command '{choice}'. Please select 0-4.{X}"


def main():
    try:
        boot()
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n  {Y}[!] Session interrupted by user. Goodbye!{X}\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
