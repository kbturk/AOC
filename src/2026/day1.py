import sys, argparse
import math
from typing import Dict, List, Set, Tuple

def arg_parser():
    parser = argparse.ArgumentParser(description = 'provide input file')
    parser.add_argument('input_file', help = 'please provide text input file', type = argparse.FileType('r'))
    return parser

def main(args:str) -> int:
    inputs = arg_parser().parse_args(args[1:])
    l = [int(line.rstrip('\n')) for line in inputs.input_file]
    print(l)
    s = set(l)
    d: Dict[str, int] = {k: l.count(k) for k in s}
    d1 = dict(sorted(d.items(), key=lambda item: item[1], reverse=True)[:3]) #part1
    print(f'{d1}: {math.prod(d1.keys())}')
    d2 = dict(sorted(d.items(), key=lambda item: item[1])[:3]) #part2
    print(f'{d2}: {math.prod(d2.keys())}')
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
