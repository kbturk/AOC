import sys, argparse
from typing import Dict, List, Set, Tuple


def arg_parser():
    parser = argparse.ArgumentParser(description = 'provide input file')
    parser.add_argument('replacement_file', help = 'please provide text input file', type = argparse.FileType('r'))
    return parser

def main(args: List[str]) -> int:
    inputs = arg_parser().parse_args(args[1:])
    instructions = [line.rstrip('\n') for line in inputs.replacement_file]
    elfsum = []
    tot = 0
    for x in instructions:
        if x == '':
            elfsum.append(tot)
            tot = 0
        elif x.isdigit():
            tot += int(x)
        else: print(f"DANGER: {x}")
    elfsum.sort()
    print(f" has {sum(elfsum[-3:])}")
    return 1

if __name__ == '__main__':
    sys.exit(main(sys.argv))
