
#!/usr/bin/env python3

import requests
import argparse
import shlex
import re
import sys

from bs4 import BeautifulSoup
from urllib.parse import urlparse
from collections import OrderedDict

from blacklib import *


# Cores ANSI
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"


def banner():

    print(f"""
{RED}{BOLD}
 _   _         _   ____                _         
| |_| |___ ___| |_|    \ ___ _____ ___|_|___ ___ 
| . | | .'|  _| '_|  |  | . |     | .'| |   |_ -|
|___|_|__,|___|_,_|____/|___|_|_|_|__,|_|_|_|___|

        BLACK RECON - NETCRAFT
{RESET}""")


def normalize_target(target):

    target = target.strip()

    if not target.startswith(("http://", "https://")):
        target = "https://" + target

    parsed = urlparse(target)

    if not parsed.hostname:
        raise ValueError("Invalid domain")

    return target


def get_report(target):

    url = "https://sitereport.netcraft.com/"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (X11; Linux x86_64) "
            "AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Language": "en-US,en;q=0.9"
    }

    try:

        response = requests.get(
            url,
            params={"url": target},
            headers=headers,
            timeout=30
        )

        response.raise_for_status()

        return response.text

    except requests.RequestException as error:

        print(f"{RED}[!] Netcraft error: {error}{RESET}")

        return None


def clean_text(element):

    return re.sub(
        r"\s+",
        " ",
        element.get_text(" ", strip=True)
    )


def extract_report(html):

    soup = BeautifulSoup(html, "html.parser")

    report = OrderedDict()

    tables = soup.find_all("table")

    for table in tables:

        heading = table.find_previous(
            re.compile(r"^h[1-4]$")
        )

        section = (
            clean_text(heading)
            if heading
            else "Other information"
        )

        if section not in report:
            report[section] = []

        for row in table.find_all("tr"):

            cells = row.find_all(["th", "td"])

            values = [
                clean_text(cell)
                for cell in cells
            ]

            values = [value for value in values if value]

            if values:
                report[section].append(values)

    return soup, report


def display_report(target, soup, report):

    print(f"\n{BLUE}{'=' * 65}{RESET}")
    print(f"{BOLD} TARGET: {target}{RESET}")
    print(f"{BLUE}{'=' * 65}{RESET}")

    if soup.title:

        print(
            f"\n{GREEN}Page title:{RESET} "
            f"{clean_text(soup.title)}"
        )

    if not report:

        print(
            f"\n{YELLOW}[!] No report tables found.{RESET}"
        )

        print(
            f"{YELLOW}[*] The page may have changed its HTML "
            f"structure or loaded data dynamically.{RESET}"
        )

        return

    for section, rows in report.items():

        if not rows:
            continue

        print(f"\n{CYAN}{BOLD}[ {section.upper()} ]{RESET}\n")

        for values in rows:

            if len(values) == 2:

                print(
                    f"  {YELLOW}{values[0]}:{RESET} "
                    f"{values[1]}"
                )

            else:

                print(
                    f"  {GREEN}•{RESET} "
                    + " | ".join(values)
                )

    print(f"\n{BLUE}{'=' * 65}{RESET}")


def run_with_target(target):

    try:

        target = normalize_target(target)

    except ValueError:

        print(f"{RED}[!] Invalid target: {target}{RESET}")
        return

    print(f"\n{YELLOW}[*] Querying Netcraft...{RESET}")
    print(f"{YELLOW}[*] Target: {target}{RESET}")

    html = get_report(target)

    if html is None:
        return

    soup, report = extract_report(html)

    display_report(target, soup, report)

    print(f"\n{GREEN}[+] Scan completed.{RESET}")
    
    try:
        input(f"\n{YELLOW}CTR + C to continue...\n{RESET}")
    except KeyboardInterrupt:
        os.system("cls" if os.name == "nt" else "clear")
        return


def run_with_lists(targets):

    for target in targets:

        run_with_target(target)


def get_saved_targets(target_list):

    if hasattr(target_list, "get_targets"):

        targets = target_list.get_targets()

    elif hasattr(target_list, "targets"):

        targets = target_list.targets

    else:

        targets = target_list

    if not targets or targets == "no targets!":

        print(f"{RED}[!] No saved targets found.{RESET}")
        return []

    if isinstance(targets, str):
        targets = [targets]

    return targets


def main(target_list):
    os.system("cls" if os.name == "nt" else "clear")

    parser = argparse.ArgumentParser(
        prog="blackNetcraft",
        description="Netcraft Site Report module"
    )

    parser.add_argument(
        "-t", "--target",
        nargs="+",
        help="Set target domain"
    )

    parser.add_argument(
        "-at", "--all-targets",
        action="store_true",
        help="Scan all saved targets"
    )

    print(f"{CYAN}Type 'help' to see options or 'exit' to return.{RESET}")

    while True:
        banner()
        parser.print_help()
        
        try:

            command = input(
                f"\n{BOLD}{RED}blackNetcraft #> {RESET}"
            )

            if not command.strip():
                continue

            if command.lower().strip() in ["exit", "back"]:
                break

            if command.lower().strip() == "help":

                parser.print_help()
                continue

            try:

                args = parser.parse_args(
                    shlex.split(command)
                )

            except SystemExit:

                continue

            if args.target:

                run_with_lists(args.target)

            elif args.all_targets:

                targets = get_saved_targets(target_list)

                if targets:
                    run_with_lists(targets)

            else:

                parser.print_help()

        except KeyboardInterrupt:

            print(f"\n{YELLOW}[!] Returning to framework...{RESET}")
            break

        except EOFError:

            break
