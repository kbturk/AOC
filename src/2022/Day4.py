import sys, argparse
from typing import Dict, List, Set, Tuple


def arg_parser():
    parser = argparse.ArgumentParser(description = 'provide input file')
    parser.add_argument('replacement_file', help = 'please provide text input file', type = argparse.FileType('r'))
    return parser

def main(args: List[str]) -> int:
    inputs = arg_parser().parse_args(args[1:])
    instructions = [line.rstrip('\n') for line in inputs.replacement_file]

    tot = 0
    tot2 = 0
    for line in instructions:
        sec1,sec2 = line.split(',')
        sec1 = [int(a) for a in sec1.split('-')]
        sec2 = [int(a) for a in sec2.split('-')]
        if (sec1[0] >= sec2[0] and sec1[1] <= sec2[1]) or (sec2[0] >= sec1[0] and sec2[1] <= sec1[1]):
                tot += 1
        if sec1[0] in range(sec2[0],sec2[1]+1) or sec1[1] in range(sec2[0],sec2[1]+1) or sec2[0] in range(sec1[0],sec1[1]+1) or sec2[0] in range(sec1[0],sec1[1]+1):
            tot2 += 1
    print(tot,tot2)

    return 1

if __name__ == '__main__':
    sys.exit(main(sys.argv))
