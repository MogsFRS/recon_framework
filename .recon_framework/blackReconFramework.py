import argparse
import subprocess
import sys
import os
from tools import blackNetCraft
from time import sleep
from target import Target_list
from tools import blackDNS
from tools import blackPorts
from tools import blackCrawl
from tools import blackMail

BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
RESET = "\033[0m"

new_targets = Target_list([])

def read_pipe():
    if not sys.stdin.isatty():
        targets = sys.stdin.read().splitlines()

        for target in targets:
            if target.strip():
                new_targets.targets.append(target.strip())

        if os.name == "nt":
            sys.stdin = open("CONIN$", "r")
        else:
            sys.stdin = open("/dev/tty", "r")

def menu():
    while True:
        os.system("cls" if os.name == "nt" else "clear")

        print(rf"""{RED}{BOLD}
 /$$       /$$                     /$$       /$$$$$$$                                         
| $$      | $$                    | $$      | $$__  $$                                        
| $$$$$$$ | $$  /$$$$$$   /$$$$$$$| $$   /$$| $$  \ $$  /$$$$$$   /$$$$$$$  /$$$$$$  /$$$$$$$ 
| $$__  $$| $$ |____  $$ /$$_____/| $$  /$$/| $$$$$$$/ /$$__  $$ /$$_____/ /$$__  $$| $$__  $$
| $$  \ $$| $$  /$$$$$$$| $$      | $$$$$$/ | $$__  $$| $$$$$$$$| $$      | $$  \ $$| $$  \ $$
| $$  | $$| $$ /$$__  $$| $$      | $$_  $$ | $$  \ $$| $$_____/| $$      | $$  | $$| $$  | $$
| $$$$$$$/| $$|  $$$$$$$|  $$$$$$$| $$ \  $$| $$  | $$|  $$$$$$$|  $$$$$$$|  $$$$$$/| $$  | $$
|_______/ |__/ \_______/ \_______/|__/  \__/|__/  |__/ \_______/ \_______/ \______/ |__/  |__/
{RESET}                                                                        
--------------------------------------------------
{BOLD}
    [1] set Target(s)      [2] blackDNS

    [3] blackPorts         [4] blackCrawl 

    [5] blackMail          [6] blackNetCraft
{RESET} 
--------------------------------------------------
""")

        call_tools()


def call_tools():
    
    try:  
        tool = int(input(f"{RED}{BOLD}#>{RESET} "))

        match tool:
            case 1:
                new_targets.set_targets()
                os.system("cls" if os.name == "nt" else "clear")

            case 2:
                os.system('clear')
                blackDNS.main(new_targets.targets)

            case 3:
                blackPorts.main(new_targets.targets)

            case 4:
                blackCrawl.main(new_targets.targets)
            case 5:
                blackMail.main(new_targets.targets)
            case 6:
                blackNetCraft.main(new_targets.targets)
            case 0:
                sys.exit()
    except KeyboardInterrupt:
        os.system("cls" if os.name == "nt" else "clear")
        print(f'''\n                          {GREEN}                                               __             ______
  ___ ___ ___   __ _____  __ __  ___ ___  ___ ________   _______ _    __/ /  ___  __ __/ / / /
 (_-</ -_) -_) / // / _ \/ // / (_-</ _ \/ _ `/ __/ -_) / __/ _ \ |/|/ / _ \/ _ \/ // /_/_/_/ 
/___/\__/\__/  \_, /\___/\_,_/ /___/ .__/\_,_/\__/\__/  \__/\___/__,__/_.__/\___/\_, (_|_|_)  
              /___/               /_/                                           /___/         {RESET}''')
        sleep(0.45)
        os.system("cls" if os.name == "nt" else "clear")
        exit()


def main():
    read_pipe()
    menu()


if __name__ == '__main__':
    main()
   
