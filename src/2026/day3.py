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


def parse_input_array(args:list[str]) ->list[str]:
    '''
    parse content of a single input file into a single string
    '''
    inputs = arg_parser().parse_args(args[1:])
    return [line.rstrip('\n') for line in inputs.input_file]

CORNER = '#'

def main(args:list[str]) -> int:
    l = parse_input_array(args)
    
    x,y = 0,0
    tot_squares = 0
    tot_squares2 = 0

    #canvas has a max size. Calculate this plus largest square
    canvas_x, canvas_y = len(l[0]), len(l)
    max_square = min(canvas_x, canvas_y)

    #Squares start with h/w +1..n
    for s in range(1, max_square):
        for i in range(canvas_x - s):
            for j in range(canvas_y - s):
                tot_squares += int(l[i][j] == l[i][j+s] == l[i+s][j+s] == l[i+s][j] == CORNER)

    print(tot_squares)

    #Part 2: rotate squares. 
    #Squares start with h/w +1..n
    for ms in range(1, max_square):
        for s in range(1, ms):
            sa, sb = ms - s, s
            for i in range(canvas_x - ms):
                for j in range(sa, canvas_y - s):
                    #print(f'ms: {ms}, s: {s}, sa: {sa}, sb: {sb}, i: {i}, j: {j}')
                    #print('coords:')
                    # sa = 1, sb = 3
                    coord1 = [i, j]
                    coord2 = [coord1[0] + sa, coord1[1] + sb] # i + sa, j + sb: i + 1, j + 3
                    coord3 = [coord2[0] + sb, coord2[1] - sa]# i + sa + sb, j - sa + sb: i + 4, j + 2
                    coord4 = [coord3[0] - sa, coord3[1] - sb]# i + sb, j  - sa: i + 3, j - 1
                    try:
                        r1, r2, r3, r4 = l[i][j], l[i + sa][j + sb], l[i + sa + sb][j - sa + sb], l[i + sb][ j - sa] 
                    
                        tot_squares += int(r1 == r2 == r3 == r4 == CORNER)
                    except:
                        print(f'ran into issue when using: {ms}: {coord1}, {coord2}, {coord3}, {coord4} tot is: {tot_squares}')

    print(f'part 2: {tot_squares}')

    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
