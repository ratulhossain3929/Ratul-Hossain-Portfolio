#!/usr/bin/env bash
# Termux-OS Plus: add-on for Termux-OS by H4Ck3R0 (https://github.com/h4ck3r0/Termux-os)
DIR="$(cd "$(dirname "$0")" && pwd)"
CONF="$HOME/.termux-plus.conf"
BANNER="$HOME/.termux-plus-banner.sh"
LOCK="$HOME/.termux-lock.sh"
COLORS="$HOME/.termux/colors.properties"
G='\033[1;32m'; C='\033[1;36m'; Y='\033[1;33m'; R='\033[1;31m'; N='\033[0m'

TEXT="TERMUX OS"; NAME="user"; MOTTO="Welcome back!"; BCOLOR="#00ff99"
[ -f "$CONF" ] && . "$CONF"

save() {
    printf 'TEXT=%q\nNAME=%q\nMOTTO=%q\nBCOLOR=%q\n' \
        "$TEXT" "$NAME" "$MOTTO" "$BCOLOR" > "$CONF"
}

say() { echo -e "$1$2$N"; sleep 1; }

is_hex() { [[ "$1" =~ ^#[0-9a-fA-F]{6}$ ]]; }

# ask_color "label" -> result in $COLOR
ask_color() {
    echo -e "${Y}red green blue cyan pink yellow white black, or #RRGGBB${N}"
    read -rp "$1: " COLOR
    case "${COLOR,,}" in
        red) COLOR="#ff5555" ;;    green) COLOR="#00ff99" ;;
        blue) COLOR="#3b82f6" ;;   cyan) COLOR="#00e5ff" ;;
        pink) COLOR="#ff79c6" ;;   yellow) COLOR="#ffd75f" ;;
        white) COLOR="#f8f8f2" ;;  black) COLOR="#000000" ;;
    esac
    is_hex "$COLOR" || { say "$R" "Invalid color"; return 1; }
}

set_color() {
    mkdir -p "$HOME/.termux"; touch "$COLORS"
    sed -i "/^[[:space:]]*$1[[:space:]]*[:=]/d" "$COLORS"
    printf '\n%s=%s\n' "$1" "$2" >> "$COLORS"
}

reload() { command -v termux-reload-settings >/dev/null && termux-reload-settings; }

write_banner() {
    cat > "$BANNER" << 'EOF'
#!/usr/bin/env bash
. "$HOME/.termux-plus.conf"
h=${BCOLOR#\#}
printf '\033[1;38;2;%d;%d;%dm' "0x${h:0:2}" "0x${h:2:2}" "0x${h:4:2}"
if command -v figlet >/dev/null; then
    figlet -w "$(tput cols)" -- "$TEXT"
else
    printf '== %s ==\n' "$TEXT"
fi
printf '\n User : %s\n %s\n\033[0m\n' "$NAME" "$MOTTO"
EOF
}

# hook FILE TAG top|bottom LINE   (empty LINE removes the hook)
hook() {
    [ -f "$1" ] || return 0
    sed -i "/#$2\$/d" "$1"
    [ -z "$4" ] && return 0
    if [ "$3" = top ]; then
        { echo "$4 #$2"; cat "$1"; } > "$1.tmp" && cat "$1.tmp" > "$1" && rm "$1.tmp"
    else
        echo "$4 #$2" >> "$1"
    fi
}

install_banner() {
    command -v figlet >/dev/null || pkg install -y figlet
    save; write_banner; touch ~/.bashrc
    local f
    for f in ~/.bashrc ~/.zshrc ~/.config/fish/config.fish; do
        [ -f "$f" ] && sed -i '/termux-os-banner\.sh$/d' "$f"   # avoid two banners
    done
    hook ~/.bashrc tplus-banner bottom 'bash ~/.termux-plus-banner.sh'
    hook ~/.zshrc tplus-banner bottom 'bash ~/.termux-plus-banner.sh'
    hook ~/.config/fish/config.fish tplus-banner bottom \
        'status is-interactive; and bash ~/.termux-plus-banner.sh'
    say "$G" "Banner saved. Open a new session."
}

front_text() {
    local v
    read -rp "Banner text [$TEXT]: " v; TEXT=${v:-$TEXT}
    read -rp "Your name [$NAME]: " v; NAME=${v:-$NAME}
    read -rp "Motto [$MOTTO]: " v; MOTTO=${v:-$MOTTO}
    ask_color "Banner color" && BCOLOR=$COLOR
    install_banner
}

themes() {
    echo "1) Hacker  2) Ocean  3) Dracula  4) Light"
    local n fg bg
    read -rp "Theme: " n
    case $n in
        1) fg="#00ff66"; bg="#000000" ;;
        2) fg="#cdefff"; bg="#06283d" ;;
        3) fg="#f8f8f2"; bg="#282a36" ;;
        4) fg="#202020"; bg="#fafafa" ;;
        *) return ;;
    esac
    set_color foreground "$fg"; set_color background "$bg"
    set_color cursor "$fg"; reload
    say "$G" "Theme applied"
}

lock_on() {
    local a b
    read -rsp "New password: " a; echo
    read -rsp "Again: " b; echo
    [ -n "$a" ] && [ "$a" = "$b" ] || { say "$R" "Passwords do not match"; return; }
    cat > "$LOCK" << EOF
#!/usr/bin/env bash
HASH=$(printf '%s' "$a" | sha256sum | cut -d' ' -f1)
EOF
    cat >> "$LOCK" << 'EOF'
stty -isig 2>/dev/null          # blocks Ctrl+C and Ctrl+Z
trap 'stty isig 2>/dev/null' EXIT
for i in 1 2 3; do
    read -rsp " Key [$i/3]: " p; echo
    [ "$(printf '%s' "$p" | sha256sum | cut -d' ' -f1)" = "$HASH" ] && exit 0
done
exit 1
EOF
    chmod 600 "$LOCK"; touch ~/.bashrc
    local line='[ -f ~/.termux-lock.sh ] && { bash ~/.termux-lock.sh || exit; }'
    hook ~/.bashrc tplus-lock top "$line"
    hook ~/.zshrc tplus-lock top "$line"
    hook ~/.config/fish/config.fish tplus-lock top \
        'status is-interactive; and test -f ~/.termux-lock.sh; and begin; bash ~/.termux-lock.sh; or exit; end'
    say "$G" "Lock enabled"
}

lock_off() {
    [ -f "$LOCK" ] || { say "$Y" "No lock set"; return; }
    bash "$LOCK" || { say "$R" "Wrong password"; return; }
    rm "$LOCK"
    local f
    for f in ~/.bashrc ~/.zshrc ~/.config/fish/config.fish; do hook "$f" tplus-lock; done
    say "$G" "Lock removed"
}

portfolio() {
    [ -f "$DIR/ratul_terminal.py" ] || { say "$R" "Put ratul_terminal.py in $DIR"; return; }
    command -v python >/dev/null || pkg install -y python
    python "$DIR/ratul_terminal.py"
}

while true; do
    clear
    echo -e "${C}╔══════════════════════════════╗"
    echo -e "║        TERMUX-OS PLUS        ║"
    echo -e "╚══════════════════════════════╝${N}"
    echo -e "${G}
 1) Front text & banner
 2) Text color
 3) Background color
 4) Ready themes
 5) Preview banner
 6) Cyber Lock ON
 7) Cyber Lock OFF
 8) Portfolio
 9) Original Termux-OS menu
 0) Exit${N}"
    read -rp " Select: " choice || break
    case $choice in
        1) front_text ;;
        2) ask_color "Text color" && set_color foreground "$COLOR" && { reload; say "$G" "Done"; } ;;
        3) ask_color "Background" && set_color background "$COLOR" && { reload; say "$G" "Done"; } ;;
        4) themes ;;
        5) save; write_banner; bash "$BANNER"; read -rp "Press Enter..." ;;
        6) lock_on ;;
        7) lock_off ;;
        8) portfolio ;;
        9) if [ -f "$DIR/os.sh" ]; then bash "$DIR/os.sh"
           else say "$R" "Put this file inside the Termux-os folder"; fi ;;
        0) break ;;
    esac
done
