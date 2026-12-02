import os
import sys

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/input.txt') as f:
        for line in f.readlines():
            input.append(list(line.replace("\n","")))
    
    print("Part 1: " + str(solve(input, 10)))
    print("Part 2: " + str(solve(input, 1000000000000000)))

LEFT = (-1,0)
UP = (0,-1)
DOWN = (0,1)
RIGHT = (1,0)

def solve(box, t):
    H = len(box)
    W = len(box[0])
    e = 0
    state = {
        "pos" : (0,0),
        "dir" : RIGHT,
        "r" : 1,
        "l" : 1
    }
    cache = dict()
    looped = False
    i = 0
    while i < t:
        key = (state["pos"][1], state["l"], state["r"])
        if key in cache and not looped:
            (ci, ce) = cache[key]
            di = i-ci
            de = e-ce
            loops = (t-i) // di
            e = (e + de * loops) % 94905947
            i = i + di * loops
            looped = True
            continue
        cache[key] = (i,e)
        state["pos"] = (0, state["pos"][1])
        done = set()
        while state["pos"][0] < W:
            if state["pos"][0] < 0:
                stepBack(state)
                if state["pos"][1] < H//2:
                    turnRight(state)
                else:
                    turnLeft(state)
            elif state["pos"][1] >= H:
                stepBack(state)
                turnLeft(state)
            elif state["pos"][1] < 0:
                stepBack(state)
                turnRight(state)
            else:
                if state["pos"] not in done:
                    done.add(state["pos"])
                    square = box[state["pos"][1]][state["pos"][0]]
                    match square:
                        case "/":
                            if state["dir"] == LEFT or state["dir"] == RIGHT:
                                turnLeft(state)
                            else:
                                turnRight(state)
                        case "\\":
                            if state["dir"] == LEFT or state["dir"] == RIGHT:
                                turnRight(state)
                            else:
                                turnLeft(state)
                        case "+":
                            if state["l"] < state["r"]:
                                turnLeft(state)
                            elif state["l"] > state["r"]:
                                turnRight(state)
            step(state)
        e = (e + state["l"] * state["r"]) % 94905947
        i += 1
    return e

def turnLeft(state):
    if state["dir"] == LEFT:
        state["dir"] = DOWN
    elif state["dir"] == DOWN:
        state["dir"] = RIGHT
    elif state["dir"] == RIGHT:
        state["dir"] = UP
    elif state["dir"] == UP:
        state["dir"] = LEFT
    state["l"] = (state["l"] % 23) + 1

def turnRight(state):
    if state["dir"] == LEFT:
        state["dir"] = UP
    elif state["dir"] == DOWN:
        state["dir"] = LEFT
    elif state["dir"] == RIGHT:
        state["dir"] = DOWN
    elif state["dir"] == UP:
        state["dir"] = RIGHT
    state["r"] = (state["r"] % 23) + 1

def step(state):
    state["pos"] = (state["pos"][0] + state["dir"][0], state["pos"][1] + state["dir"][1])

def stepBack(state):
    state["pos"] = (state["pos"][0] - state["dir"][0], state["pos"][1] - state["dir"][1])

if __name__ == "__main__":
    sys.exit(main())