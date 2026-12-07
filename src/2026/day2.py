import sys, argparse
from typing import Dict, List, Set, Tuple

def arg_parser():
    parser = argparse.ArgumentParser(description = 'provide input file')
    parser.add_argument('input_file', help = 'please provide text input file', type = argparse.FileType('r'))
    return parser


def parse_input_str(args:list[str]) ->str:
    '''
    parse content of a single input file into a single string
    '''
    inputs = arg_parser().parse_args(args[1:])
    return ''.join([line.rstrip('\n') for line in inputs.input_file])

WAYPOINTS = 'roygbv'
CUSTOM_SORT = ['r', 'v', 'b', 'g', 'y', 'o']

def train_distance(l: str) -> int:
    i, tot = 0, 0
    for x in l:
        i = (i + 1) % len(WAYPOINTS)
        n = 1
        while WAYPOINTS[i] != x:
            #print(f'x: {x}, i: {i} resulting in {WAYPOINTS[i]}, n: {n}. Advance i, n')
            n += 1
            i = (i + 1) % len(WAYPOINTS)
        tot += n
    print(f'tot: {tot}')
    return 0

def main(args:list[str]) -> int:
    l = parse_input_str(args)

    #part 1
    train_distance(l)

    #part 2
    l_sorted = sorted(l, key=lambda x: CUSTOM_SORT.index(x))
    train_distance(l_sorted)
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
