BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
RESET = "\033[0m"


class Target_list:
    def __init__(self, targets):
        self.targets = targets

    def get_targets(self):
        if len(self.targets) != 0:
            return self.targets
        else:
            return 'no targets!'

    def set_targets(self):
        i = 0
        print(f'{MAGENTA}{BOLD}write the targets and press enter, ctrl + c to terminate:{RESET}\n')



        try:
            while True:
                i += 1
                target = input(f'target{i} #> ')

                if target.strip():
                    self.targets.append(target.strip())

        except KeyboardInterrupt:
            print('\nTargets saved!')
            