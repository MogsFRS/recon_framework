
import os
import re
import argparse
import shlex
import requests

from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
RESET = "\033[0m"


def logo():
    print(rf"""{MAGENTA}
▗▄▄▖ ▗▖    ▗▄▖  ▗▄▄▖▗▖ ▗▖▗▖  ▗▖ ▗▄▖ ▗▄▄▄▖▗▖   
▐▌ ▐▌▐▌   ▐▌ ▐▌▐▌   ▐▌▗▞▘▐▛▚▞▜▌▐▌ ▐▌  █  ▐▌   
▐▛▀▚▖▐▌   ▐▛▀▜▌▐▌   ▐▛▚▖ ▐▌  ▐▌▐▛▀▜▌  █  ▐▌   
▐▙▄▞▘▐▙▄▄▖▐▌ ▐▌▝▚▄▄▖▐▌ ▐▌▐▌  ▐▌▐▌ ▐▌▗▄█▄▖▐▙▄▄▖
 {RESET}                                             
                                              
                                              
""")


def normalize_target(target):

    target = target.strip()

    if not target.startswith(("http://", "https://")):
        target = "https://" + target

    return target.rstrip("/")


def request(url):

    header = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:78.0) Gecko/20100101 Firefox/78.0"
    }

    try:
        response = requests.get(
            url,
            headers=header,
            timeout=10
        )

        response.raise_for_status()
        return response.text

    except KeyboardInterrupt:
        raise

    except requests.exceptions.SSLError:

        if url.startswith("https://"):

            print(f"{YELLOW}[*] HTTPS failed, trying HTTP...{RESET}")

            try:
                http_url = url.replace("https://", "http://", 1)

                response = requests.get(
                    http_url,
                    headers=header,
                    timeout=10
                )

                response.raise_for_status()
                return response.text

            except requests.RequestException as error:
                print(f"{RED}[!] Request error: {error}{RESET}")
                return None

        return None

    except requests.RequestException as error:
        print(f"{RED}[!] Request error: {error}{RESET}")
        return None


def get_links(html, base_url, domain):

    links = []

    soup = BeautifulSoup(html, "html.parser")
    tags_a = soup.find_all("a", href=True)

    for tag in tags_a:

        link = urljoin(base_url, tag["href"])
        parsed = urlparse(link)

        if parsed.scheme not in ("http", "https"):
            continue

        if parsed.hostname != domain:
            continue

        link = link.split("#")[0]

        if link and link not in links:
            links.append(link)

    return links


def get_emails(html):

    emails = re.findall(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        html
    )

    return emails


def crawl(start_url):

    to_crawl = [start_url]
    crawled = set()
    emails_found = set()

    domain = urlparse(start_url).hostname

    while to_crawl:

        url = to_crawl.pop()

        if url in crawled:
            continue

        html = request(url)

        if html:

            links = get_links(html, url, domain)

            for link in links:

                if link not in crawled and link not in to_crawl:
                    to_crawl.append(link)

            emails = get_emails(html)

            for email in emails:

                if email not in emails_found:

                    print(f"{GREEN}[+] Email found: {email}{RESET}")
                    emails_found.add(email)

        crawled.add(url)

    print(f"\n{YELLOW}[+] Done{RESET}")
    print(f"{GREEN}[+] Pages visited: {len(crawled)}{RESET}")
    print(f"{GREEN}[+] Emails found: {len(emails_found)}{RESET}")


def run_with_lists(targets, args):

    if isinstance(targets, str):
        targets = [targets]

    try:
        for target in targets:
            run_with_target(target, args)

    except KeyboardInterrupt:
        try:
            input(f"\n{YELLOW}interrupted by user, CTRL + C to menu...{RESET}")

        except KeyboardInterrupt:
            os.system("cls" if os.name == "nt" else "clear")
            return

        return


def run_with_target(target, args):

    try:
        target = normalize_target(target)

        if not urlparse(target).hostname:
            print(f"{RED}[!] Invalid target{RESET}")
            return

        print(f"\n{CYAN}[*] Target: {target}{RESET}")

        crawl(target)

    except KeyboardInterrupt:
        try:
            input(f"\n{YELLOW}interrupted by user, CTRL + C to menu...{RESET}")
        except KeyboardInterrupt:
            os.system("cls" if os.name == "nt" else "clear")
            return
        return


def main(target_list):

    os.system("cls" if os.name == "nt" else "clear")

    parser = argparse.ArgumentParser(
        description="A lightweight email reconnaissance tool"
    )

    parser.add_argument(
        "-at", "--all-targets",
        action="store_true",
        help="Find emails in all saved targets"
    )

    parser.add_argument(
        "-t", "--target",
        help="Set a single target domain"
    )

    try:
        while True:

            logo()
            parser.print_help()

            command = input(f"\n{MAGENTA}{BOLD}blackEmails #>{RESET} ")

            if not command.strip():
                continue

            try:
                args = parser.parse_args(shlex.split(command))

            except SystemExit:
                continue

            if "-t" in shlex.split(command) and not args.target:
                print(f"{MAGENTA}you need to inform something{RESET}.")
                continue

            if args.target:
                run_with_target(args.target, args)

            elif args.all_targets:
                run_with_lists(target_list, args)

            else:
                print(f"{MAGENTA}Nothing selected!{RESET}")

    except KeyboardInterrupt:
        return
