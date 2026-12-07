import sys, argparse
from typing import Dict, List, Set, Tuple

hands = {"A":1,"B":2,"C":3,"X":1,"Y": 2, "Z":3}

def arg_parser():
    parser = argparse.ArgumentParser(description = 'provide input file')
    parser.add_argument('replacement_file', help = 'please provide text input file', type = argparse.FileType('r'))
    return parser

def b_wins(a, b) -> int:
    if hands[a] == hands[b]:
        return 3
    if a ==  "A": #Rock
        if  b == "Y": #Paper
            return 6
        else: #Scissors
            return 0

    if a == "B": #Paper
        if b == "Z": #Scissors
            return 6
        else: #Rock
            return 0

    if a == "C": #Scissors
        if b == "X": #Rock
            return 6
        else: #Paper
            return 0

def b_choice(a,b) -> str:
    if b == "X": #need to lose
        if a == "A": #Rock
            return "Z" #Scissors
        if a == "B": #Paper
            return "X" #Rock
        if a == "C": #Scissors
            return "Y" #Paper
    if b == "Y": #draw
        if a == "A":
            return "X"
        if a == "B":
            return "Y"
        if a == "C":
            return "Z"
    if b == "Z": #win
        if a == "A": #Rock
            return "Y"
        if a == "B": #Paper
            return "Z"
        if a == "C": #Scissors
            return "X"

def main(args: List[str]) -> int:
    inputs = arg_parser().parse_args(args[1:])
    instructions = [ line.rstrip('\n').rsplit() for line in inputs.replacement_file] 
    tot = 0
    for h in instructions:
        tot += hands[b_choice(h[0],h[1])] + b_wins(h[0],b_choice(h[0],h[1]))
        #print(h[0], b_choice(h[0],h[1]))
        #print(hands[b_choice(h[0],h[1])], b_wins(h[0], b_choice(h[0],h[1])),tot)
    print(tot)

    return 1

if __name__ == '__main__':
    sys.exit(main(sys.argv))
