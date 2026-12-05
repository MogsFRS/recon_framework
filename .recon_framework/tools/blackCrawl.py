
import argparse
import requests
import shlex
import sys
import os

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
    print(rf"""{RED}
    __    __           __   ______                    __
   / /_  / /___ ______/ /__/ ____/________ __      __/ /
  / __ \/ / __ `/ ___/ //_/ /   / ___/ __ `/ | /| / / / 
 / /_/ / / /_/ / /__/ ,< / /___/ /  / /_/ /| |/ |/ / /  
/_.___/_/\__,_/\___/_/|_|\____/_/   \__,_/ |__/|__/_/   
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

    except requests.RequestException as error:
        print(f"{RED}[!] Request error: {error}{RESET}")
        return None


def get_links(html, base_url, domain):
    links = []

    try:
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

    except Exception as error:
        print(f"{RED}[!] Link error: {error}{RESET}")
        return []


def crawl(start_url):
    try:
        to_crawl = [start_url]
        crawled = set()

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

                print(f"{GREEN}{url}{RESET}")

            else:
                print(f"{RED}[-] Failed: {url}{RESET}")

            crawled.add(url)

        print(f"\n{YELLOW}[+] Done. Pages visited: {len(crawled)}{RESET}")
    except KeyboardInterrupt:
        try:
            input(f'{MAGENTA}{BOLD}\nCTRL + C to menu....{RESET}')
        except KeyboardInterrupt:
            os.system("cls" if os.name == "nt" else "clear")
            return
        return


def run_with_target(target):
    target = normalize_target(target)

    print(f"\n{CYAN}[*] Target: {target}{RESET}")

    crawl(target)



def run_with_lists(targets):
    if isinstance(targets, str):
        targets = [targets]

    for target in targets:
        target = target.strip()

        if not target:
            continue

        run_with_target(target)



def main(target_list):
    parser = argparse.ArgumentParser(
        description="HTTP Web Crawler"
    )

    parser.add_argument(
        "-at", "--all-targets",
        action="store_true",
        help="Crawl all saved targets"
    )

    parser.add_argument(
        "-t", "--target",
        help="Set a single target domain"
    )



    while True:
        try:
            logo()
            parser.print_help()

            command = input(f"\n{MAGENTA}{BOLD}blackCrawl #> {RESET}")

            if not command.strip():
                continue

            args = parser.parse_args(shlex.split(command))

            if args.all_targets:
                if target_list:
                    run_with_lists(target_list)
                else:
                    print(f"{RED}[!] No saved targets{RESET}")

            elif args.target:
                run_with_target(args.target)

            else:
                parser.print_help()

        except KeyboardInterrupt:
            print()
            break

        except SystemExit:
            continue
