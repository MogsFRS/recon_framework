
import argparse
import dns.resolver
import socket
import shlex
import subprocess

BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
RESET = "\033[0m"

wanted_fields = [
    "Domain Name",
    "Registry Domain ID",
    "Registrar",
    "Registrar WHOIS Server",
    "Registrar URL",
    "Creation Date",
    "Updated Date",
    "Registry Expiry Date",
    "Domain Status",
    "Name Server"
]

record_types = ["A", "AAAA", "CNAME", "MX", "NS", "SOA", "TXT"]


def logo():
    print(fr"""{MAGENTA}{BOLD}
    \|      |               |     __ \    \  |   ___|
    __ \   |   _` |   __|  |  /  |   |    \ | \___ \
    |   |  |  (   |  (       <   |   |  |\  |       |
    .__/  _| \__,_| \___| _|\_\ ____/  _| \_| _____/ {RESET}
    """)

    print("-" * 50)


# Função host
def host(target):
    try:
        print("-" * 50)

        result = socket.gethostbyname_ex(target)

        print(f"{GREEN}{BOLD}Hostname:{RESET} {YELLOW}{result[0]}{RESET}")

        for ip in result[2]:
            print(f"{GREEN}{BOLD}IP:{RESET} {ip}")

        print("-" * 50)

    except socket.gaierror:
        return


# Função WHOIS
def whois(target):
    server = "whois.verisign-grs.com"

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(10)
            sock.connect((server, 43))

            sock.sendall(f"{target}\r\n".encode())

            response = b""

            while True:
                data = sock.recv(4096)

                if not data:
                    break

                response += data

            output = response.decode(errors="replace")

            # print("Campos:", wanted_fields)
            # print("Resposta recebida:", repr(output))

        print('\n')
        for line in output.splitlines():

            if line.startswith("NOTICE:"):
                break

            for field in wanted_fields:
                if field.lower() in line.lower():
                    print(line)
                    break
        print("-" * 50)

    except OSError as error:
        print(f"{RED}{BOLD}Error on WHOIS lookup:{RESET} {error}")

    except subprocess.TimeoutExpired:
        print(f"{RED}{BOLD}execeded whois lookup timeout.{RESET}")


# Função run_with_target
def run_with_target(target, args):

    if args.host:
        host(target)

    if args.whois:
        whois(target)

    resolver = dns.resolver.Resolver()

    for record_type in record_types:
        try:
            answers = resolver.resolve(target, record_type)

        except dns.resolver.NoAnswer:
            continue

        except dns.resolver.NXDOMAIN:
            print(f"Domain not found: {target}")
            break

        except dns.resolver.NoNameservers:
            print(f"No nameservers available: {target}")
            continue

        except dns.resolver.LifetimeTimeout:
            print(f"DNS timeout: {target}")
            continue

        print(f"\n{RED}{BOLD}[ {record_type} RECORD ]{RESET}")

        for rdata in answers:
            print(rdata)

        print("-" * 50)

    try:
        input("\nCTRL + C to menu...")

    except KeyboardInterrupt:
        return

    try:
        input("\nCTRL + C to menu...")

    except KeyboardInterrupt:
        return


# Função run_with_lists
def run_with_lists(targets, args):
    resolver = dns.resolver.Resolver()

    for target in targets:
        print(f"\n{'-' * 50}")
        print(f"{RED}{BOLD}Target:{RESET} {target}")
        print("-" * 50)

        if args.host:
            host(target)

        if args.whois:
            whois(target)

        for record_type in record_types:
            try:
                answers = resolver.resolve(target, record_type)

            except dns.resolver.NoAnswer:
                continue

            except dns.resolver.NXDOMAIN:
                print(f"Domain not found: {target}")
                break

            except dns.resolver.NoNameservers:
                print(f"No nameservers available: {target}")
                continue

            except dns.resolver.LifetimeTimeout:
                print(f"DNS timeout: {target}")
                continue

            print(f"\n{RED}{BOLD}[ {record_type} RECORD ]{RESET}")

            for rdata in answers:
                print(rdata)

        print("-" * 50)

    try:
        input("\nCTRL + C to menu...")

    except KeyboardInterrupt:
        return


# Função principal
def main(target_list):
    parser = argparse.ArgumentParser(
        description="A DNS reconnaissance tool"
    )

    parser.add_argument(
        "-at", "--all-targets",
        action="store_true",
        help="Make a DNS enumeration for all saved targets"
    )

    parser.add_argument(
        "-t", "--target",
        help="Set a single target"
    )

    parser.add_argument(
        "-w", "--whois",
        action="store_true",
        help="Call WHOIS integration"
    )

    parser.add_argument(
        "-hst", "--host",
        action="store_true",
        help="Make host resolution"
    )

    try:
        while True:
            logo()
            parser.print_help()

            command = input(f"\n{RED}{BOLD}blackDNS #>{RESET} ")

            try:
                args = parser.parse_args(shlex.split(command))

            except SystemExit:
                continue

            if "-t" in shlex.split(command) and not args.target:
                print(f"{MAGENTA}you need to inform a domain{RESET}.")
                continue

            if args.target:
                run_with_target(args.target, args)

            elif args.all_targets:
                run_with_lists(target_list, args)

            else:
                print(f"{MAGENTA}Nothing selected!{RESET}.")

    except KeyboardInterrupt:
        return
