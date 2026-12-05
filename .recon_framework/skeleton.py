#the skeleton of the programs that I made for the recon framework

import os
import socket
import sys
import argparse
import shlex

def logo():
    print('logo')

def run_with_lists(target, args):
    try: 
        for target in targets:
            #conteudo
    except KeyboardInterrupt:
        try:
           print('interrupted by user, CTRL + C to menu...')
        except KeyboardInterrupt:
            return
        return

def run_with_target(targets, args):
    try:
        #conteudo
    except KeyboardInterrupt:
        try:
           print('interrupted by user, CTRL + C to menu...')
        except KeyboardInterrupt:
            return
        return

def main(target_list):

    os.system('clear')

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
            parser.print_help

            command = input(f"\n{RED}{BOLD}blackDNS #>{RESET} ")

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
                print(f"{MAGENTA}Nothing selected!{RESET}.")
    except KeyboardInterrupt:
        return