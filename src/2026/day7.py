import sys, argparse
from typing import Dict, List, Tuple, Any
from enum import Enum
from pydantic import BaseModel

def arg_parser():
    '''
    returns an ArgumentParser object based on input arguments.
    '''
    parser = argparse.ArgumentParser(description = 'provide input file')
    parser.add_argument('input_file', help = 'please provide text input file', type = argparse.FileType('r'))
    return parser


def parse_input_str(args:list[str]) ->str:
    '''
    parse content of a single input file into a single string
    '''
    inputs = arg_parser().parse_args(args[1:])
    return ''.join([line.rstrip('\n') for line in inputs.input_file])


def parse_input_array(args:list[str]) ->list[str]:
    '''
    parse content of a single input file into a single string
    '''
    inputs = arg_parser().parse_args(args[1:])
    return [line.rstrip('\n') for line in inputs.input_file]

INST: Dict[str, TokenBetween | TokenAt | TokenFrom] = {}

class TokenType(Enum):
    #Keywords
    AT = "at"
    FROM = "from"
    BETWEEN = "between"

class TokenAt(BaseModel):
    x: int
    y: int

class TokenFrom(BaseModel):
    parent: str
    x: int
    y: int

class TokenBetween(BaseModel):
    left: str
    right: str

def parse_AT(l):
    _l = l.split()
    key = _l[0]
    x, y = [int(x) for x in _l[-1].split(',')]
    _ti = TokenAt(x = x, y = y)
    print(key, _ti)
    INST[key] = _ti

def parse_FROM(l):
    _l = l.split()
    key = _l[0]
    parent = _l[-1]
    x, y = [int(x) for x in _l[2].split(',')]
    _ti = TokenFrom(parent=parent, x=x, y=y)
    print(key, _ti)
    INST[key] = _ti 

def parse_BETWEEN(l):
    _l = l.split()
    key = _l[0]
    left = _l[3]
    right = _l[5]
    _ti = TokenBetween(left = left, right = right)
    print(key, _ti)
    INST[key] = _ti 

def evaluate_instr(key):
    if type(INST[key]) == TokenAt:
            return evaluate_AT(key)
    elif type(INST[key]) == TokenBetween:
            return evaluate_BETWEEN(key)
    elif type(INST[key]) == TokenFrom:
            return evaluate_FROM(key)
    else:
        print("How did you get here?")
    return None

def evaluate_AT(key) -> tuple[int, int]:
    print(f'key: {key}, values: {INST[key].x, INST[key].y}')
    return INST[key].x, INST[key].y

def evaluate_FROM(key) -> tuple[int, int]:
    child = (INST[key].x, INST[key].y)
    parent = evaluate_instr(INST[key].parent)
    print(f'key: {key} parent: {parent}, child: {child}')
    return parent[0] + child[0], parent[1] + child[1]

def evaluate_BETWEEN(key) -> tuple[int, int]:
    left = evaluate_instr(INST[key].left) or (0,0)
    right = evaluate_instr(INST[key].right) or (0,0)
    betweenx = round((right[0] - left[0]) / 2) + left[0]
    betweeny = round((right[1] - left[1]) / 2) + left[1]
    print(f'key: {key}, left: {INST[key].left}, right: {INST[key].right} between: {betweenx, betweeny}')
    return betweenx, betweeny

def main(args:List[str]) -> int:
    lines = parse_input_array(args)

    for l in lines:
        if "at" in l:
            parse_AT(l)
        elif "from" in l:
            parse_FROM(l)
        elif "between" in l:
            parse_BETWEEN(l)
        else:
            print("How did you get here?")

    print(INST)
    evaluate_instr('SHOVEL')
    evaluate_instr('X')

    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
