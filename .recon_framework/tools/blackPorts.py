
import os
import socket
import sys
import argparse
import shlex


BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
RESET = "\033[0m"


def logo():
    print(rf'''{RED}  _     _            _    _____           _       
 | |   | |          | |  |  __ \         | |      
 | |__ | | __ _  ___| | _| |__) |__  _ __| |_ ___ 
 | '_ \| |/ _` |/ __| |/ /  ___/ _ \| '__| __/ __|
 | |_) | | (_| | (__|   <| |  | (_) | |  | |_\__ \
 |_.__/|_|\__,_|\___|_|\_\_|   \___/|_|  \__|___/
                                                  {RESET}
                                                  ''')
    print(f"{'-' * 50}")


def parse_ports(values):
    ports = set()

    if len(values) == 2 and all(value.isdigit() for value in values):
        start, end = map(int, values)

        if start > end:
            raise ValueError("Invalid port range")

        ports.update(range(start, end + 1))

    else:
        for value in values:
            for item in value.split(","):

                if "-" in item:
                    start, end = map(int, item.split("-", 1))

                    if start > end:
                        raise ValueError("Invalid port range")

                    ports.update(range(start, end + 1))

                else:
                    ports.add(int(item))

    if not ports or any(port < 1 or port > 65535 for port in ports):
        raise ValueError("Ports must be between 1 and 65535")

    return sorted(ports)


def run_with_lists(targets, range_of_ports, args):
    try:
        for target in targets:
            print(f"\n{GREEN}{BOLD}Target:{RESET} {YELLOW}{target}{RESET}")
            print(f"{'-' * 50}")

            for port in range_of_ports:
                try:

                    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

                    client.settimeout(0.5)

                    code = client.connect_ex((target, int(port)))

                    if code == 0:
                        print(f"{GREEN}{BOLD}[+]{RESET} {YELLOW}{port}{RESET} {GREEN}open{RESET}")

                    client.close()

                except OSError as error:
                    print(f"{RED}{BOLD}Error:{RESET} {error}")

        try:
            input(f"\n{MAGENTA}{BOLD}CTRL + C to menu...{RESET}")
        except KeyboardInterrupt:
            os.system("cls" if os.name == "nt" else "clear")
            return

    except KeyboardInterrupt:
        return


def run_with_target(target, port_range, args):
    try:
        try:
            print(f"\n{GREEN}{BOLD}Target:{RESET} {YELLOW}{target}{RESET}")
            print(f"{'-' * 50}")

            for port in port_range:

                client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

                client.settimeout(0.5)

                code = client.connect_ex((target, int(port)))

                if code == 0:
                    print(f"{GREEN}{BOLD}[+]{RESET} {YELLOW}{port}{RESET} {GREEN}open{RESET}")

                client.close()

            try:
                input(f"\n{MAGENTA}{BOLD}CTRL + C to menu...{RESET}")
            except KeyboardInterrupt:
                os.system("cls" if os.name == "nt" else "clear")
                return

        except KeyboardInterrupt:
            return
    except Exception as error:
        print(f"{RED}{BOLD}Error:{RESET} {error}")


def main(target_list):
    os.system("cls" if os.name == "nt" else "clear")

    parser = argparse.ArgumentParser(
        description="A lightweight port reconnaissance tool"
    )

    parser.add_argument(
        "-at", "--all-targets",
        action="store_true",
        help="Make a port scan for all targets"
    )

    parser.add_argument(
        "-t", "--target",
        help="Set a single target for portscan"
    )

    parser.add_argument(
        "-p", "--ports",
        nargs="+",
        metavar="PORTS",
        help="port range"
    )

    try:
        while True:
            logo()
            parser.print_help()

            command = input(f"\n{RED}{BOLD}blackPorts #>{RESET} ")

            try:
                args = parser.parse_args(shlex.split(command))
            except SystemExit:
                continue

            try:
                if args.ports:
                    port_range = parse_ports(args.ports)
                else:
                    port_range = list(range(1, 1025))

            except ValueError as error:
                print(f"{RED}{BOLD}Error:{RESET} {error}")
                continue

            if "-t" in shlex.split(command) and not args.target:
                print(f"{MAGENTA}you need to inform a target{RESET}.")
                continue

            if args.target:
                run_with_target(args.target, port_range, args)

            elif args.all_targets:
                run_with_lists(target_list, port_range, args)

            else:
                print(f"{MAGENTA}Nothing selected!{RESET}.")

    except KeyboardInterrupt:
        return
