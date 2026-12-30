import os
import random
import shutil
import sys
import time

TOOL_NAME = "ARAZ HACKS"
BASE_DIR = "/sdcard/araz"
OUTPUT_FILE = os.path.join(BASE_DIR, "guest_accounts.txt")

COLORS = [
    "\033[91m",  # Red
    "\033[92m",  # Green
    "\033[93m",  # Yellow
    "\033[94m",  # Blue
    "\033[95m",  # Magenta
    "\033[96m",  # Cyan
    "\033[97m",  # White
]
BOLD = "\033[1m"
RESET = "\033[0m"

BIG_BANNER = (
    "\n"
    "    /\\      ____       _       ____      _   _     _       ____   _  __  ____  \n"
    "   /  \\    |  _ \\     / \\     |_  /     | | | |   / \\     / ___| | |/ / / ___| \n"
    "  / /\\ \\   | |_) |   / _ \\     / /      | |_| |  / _ \\   | |     | ' /  \\___ \\ \n"
    " / ____ \\  |  _ <   / ___ \\   / /_      |  _  | / ___ \\  | |___  | . \\   ___) |\n"
    "/_/    \\_\\ |_| \\_\\ /_/   \\_\\ /____|     |_| |_|/_/   \\_\\  \\____| |_|\\_\\ |____/ \n"
    "==============================================================================\n"
    "                         A R A Z   H A C K S\n"
    "==============================================================================\n"
)

SERVERS = {
    "1": ("INDIA", "IND"),
    "2": ("BANGLADESH", "BD"),
    "3": ("SINGAPORE", "SG"),
    "4": ("INDONESIA", "ID"),
    "5": ("BRAZIL", "BR"),
    "6": ("MENA", "ME"),
    "7": ("EUROPE", "EU"),
    "8": ("NORTH AMERICA", "NA"),
}


def get_term_width(default=80):
    try:
        cols = shutil.get_terminal_size(fallback=(default, 24)).columns
        return max(48, cols)
    except Exception:
        return default


def center_text(text, width=None):
    w = width if width else get_term_width()
    return text.center(w)


def cprint(text, color=None, bold=False):
    col = color if color else random.choice(COLORS)
    prefix = f"{BOLD}{col}" if bold else col
    print(f"{prefix}{text}{RESET}")


def slow_print(text, color=None, delay=0.002, bold=False):
    col = color if color else random.choice(COLORS)
    prefix = f"{BOLD}{col}" if bold else col
    try:
        sys.stdout.write(prefix)
        for ch in text:
            sys.stdout.write(ch)
            if delay > 0:
                time.sleep(delay)
        sys.stdout.write(f"{RESET}\n")
        sys.stdout.flush()
    except KeyboardInterrupt:
        sys.stdout.write(f"{RESET}\n")
        sys.stdout.flush()
        raise


def clear_screen():
    os.system("clear" if os.name != "nt" else "cls")


def print_big_banner():
    w = get_term_width()
    col = random.choice(COLORS)
    lines = [
        center_text(line.rstrip(), w)
        for line in BIG_BANNER.splitlines()
        if line.strip()
    ]
    print(f"{BOLD}{col}\n" + "\n".join(lines) + f"\n{RESET}")


def print_server_menu():
    w = get_term_width()
    header = "================ SELECT A SERVER ================"
    footer = "================================================"
    cprint("\n" + center_text(header, w), "\033[93m", bold=True)
    print()

    box_w = min(44, max(36, w - 8))
    top = "+" + "-" * (box_w - 2) + "+"
    bot = "+" + "-" * (box_w - 2) + "+"

    for idx, (k, (name, code)) in enumerate(SERVERS.items()):
        col = COLORS[idx % len(COLORS)]
        label = f"【 {k} 】  {name}  [ {code} ]"
        mid = "|" + label.center(box_w - 2) + "|"
        cprint(center_text(top, w), col, bold=True)
        cprint(center_text(mid, w), col, bold=True)
        cprint(center_text(bot, w), col, bold=True)
        print()

    exit_label = "【 0 】  EXIT"
    exit_mid = "|" + exit_label.center(box_w - 2) + "|"
    cprint(center_text(top, w), "\033[91m", bold=True)
    cprint(center_text(exit_mid, w), "\033[91m", bold=True)
    cprint(center_text(bot, w), "\033[91m", bold=True)
    cprint("\n" + center_text(footer, w) + "\n", "\033[93m", bold=True)


def print_server_box(server_name, code):
    w = get_term_width()
    title = f"SELECTED SERVER:  {server_name}  ({code})"
    box_w = max(len(title) + 10, 52)
    top = "+" + "=" * (box_w - 2) + "+"
    mid = "|" + title.center(box_w - 2) + "|"
    bot = "+" + "=" * (box_w - 2) + "+"
    box = "\n".join(center_text(line, w) for line in (top, mid, bot))
    cprint(f"\n{box}\n", "\033[96m", bold=True)


def wrap_line(text, max_len):
    max_len = max(16, max_len)
    if len(text) <= max_len:
        return [text]
    return [text[i : i + max_len] for i in range(0, len(text), max_len)]


def print_guest_box(lines, color=None, max_content_width=64):
    w = get_term_width()
    col = color if color else random.choice(COLORS)
    expanded = []
    for line in lines:
        parts = wrap_line(line, max_content_width)
        for idx, part in enumerate(parts):
            expanded.append(part if idx == 0 else "       " + part)

    inner_width = max(len(x) for x in expanded)
    box_w = inner_width + 4
    top = "+" + "-" * (box_w - 2) + "+"
    bot = "+" + "-" * (box_w - 2) + "+"

    cprint(center_text(top, w), col, bold=True)
    for item in expanded:
        formatted = "| " + item.ljust(inner_width) + " |"
        slow_print(center_text(formatted, w), col, delay=0.002, bold=True)
        time.sleep(0.04)
    cprint(center_text(bot, w), col, bold=True)


def random_password(length=128):
    chars = "0123456789ABCDEF"
    return "".join(random.choice(chars) for _ in range(length))


def random_uid():
    return random.randint(100000000, 999999999)


def random_suffix():
    letters = "".join(random.choices("ABCDEFGHJKLMNPQRSTUVWXYZ", k=2))
    nums = random.randint(100, 9999)
    tag = random.choice(["X", "VIP", "PRO", "ID", "Z"])
    return f"_{tag}{nums}{letters}"


def ensure_output_dir():
    global BASE_DIR, OUTPUT_FILE
    try:
        os.makedirs(BASE_DIR, exist_ok=True)
        return True
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "araz_output")
        try:
            os.makedirs(fallback_dir, exist_ok=True)
            BASE_DIR = fallback_dir
            OUTPUT_FILE = os.path.join(BASE_DIR, "guest_accounts.txt")
            cprint(f"Storage fallback used: {BASE_DIR}", "\033[93m", bold=True)
            time.sleep(1.2)
            return True
        except OSError as e:
            print(f"Storage error: {e}")
            return False


def main():
    if not ensure_output_dir():
        return

    used_names = set()

    while True:
        try:
            clear_screen()
            print_big_banner()
            print_server_menu()

            choice = input(f"{BOLD}{random.choice(COLORS)}> {RESET}").strip()
            if choice == "0":
                break
            if choice not in SERVERS:
                cprint("Invalid server selected!", "\033[91m", bold=True)
                time.sleep(1)
                continue

            server_name, code = SERVERS[choice]

            raw_count = input(
                f"{BOLD}{random.choice(COLORS)}Enter number of IDs (0 to exit): {RESET}"
            ).strip()
            if raw_count.lower() in ("0", "exit", "q"):
                break
            if not raw_count.isdigit() or int(raw_count) <= 0:
                cprint("Please enter a valid number!", "\033[91m", bold=True)
                time.sleep(1)
                continue
            limit = int(raw_count)

            base_name = (
                input(f"{BOLD}{random.choice(COLORS)}Enter your ID name: {RESET}").strip()
                or "ARAZ"
            )

            clear_screen()
            print_big_banner()
            print_server_box(server_name, code)

            with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
                for i in range(1, limit + 1):
                    cprint(f"\nGenerating Guest ID [{i}/{limit}]...", "\033[93m", bold=True)
                    time.sleep(0.25)

                    uid = random_uid()
                    pwd = random_password()

                    unique_name = f"{base_name}{random_suffix()}"
                    while unique_name in used_names:
                        unique_name = f"{base_name}{random_suffix()}"
                    used_names.add(unique_name)

                    entry = (
                        f"NAME: {unique_name} | REGION: {code} | UID: {uid} | PASS: {pwd}\n"
                    )
                    f.write(entry)
                    f.flush()

                    box_lines = [
                        f"GUEST [{i}/{limit}]  |  SERVER: {server_name} ({code})",
                        f"NAME : {unique_name}",
                        f"UID  : {uid}",
                        f"PASS : {pwd}",
                    ]
                    print_guest_box(box_lines, max_content_width=64)
                    time.sleep(0.35)

            cprint(f"\nAll details saved to: {OUTPUT_FILE}", "\033[92m", bold=True)
            input(f"{BOLD}{random.choice(COLORS)}Press Enter to start again...{RESET}")
        except (KeyboardInterrupt, EOFError):
            cprint("\nExited by user.", "\033[93m", bold=True)
            break
        except OSError as e:
            cprint(f"\nFile write error: {e}", "\033[91m", bold=True)
            input(f"{BOLD}{random.choice(COLORS)}Press Enter to continue...{RESET}")


if __name__ == "__main__":
    main()
