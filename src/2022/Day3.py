import sys, argparse
from typing import Dict, List, Set, Tuple
import string


def arg_parser():
    parser = argparse.ArgumentParser(description = 'provide input file')
    parser.add_argument('replacement_file', help = 'please provide text input file', type = argparse.FileType('r'))
    return parser

def main(args: List[str]) -> int:
    inputs = arg_parser().parse_args(args[1:])
    instructions = [line.rstrip('\n') for line in inputs.replacement_file]
    d_values = dict([(a,b) for b,a in enumerate(string.ascii_letters, start = 1)])
    tot = 0
    for item in instructions:
        bisect = int(round(len(item)/2))-1
        c1 = item[:bisect+1]
        c2 = item[bisect+1:]
        #which item is in the other's list?
        for letter in c1:
            if letter in c2:
                #print(letter, d_values[letter])
                tot +=  d_values[letter]
                break
    print(tot)
    #part2
    i = 0
    tot = 0
    while i < len(instructions):
        for lr in instructions[i]:
            if lr in instructions[i] and lr in instructions[i+1] and lr in instructions[i+2]:
                tot += d_values[lr]
                break
        i +=3
    print(tot)

if __name__ == '__main__':
    sys.exit(main(sys.argv))
