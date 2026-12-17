import os

WALLS = bytes(1 if byte in (10, 35) else 0 for byte in range(256))


def shortest(maze):
    start = maze.find(83)
    goal = maze.find(69)
    cut = maze.find(10)
    stride = (cut if cut >= 0 else len(maze)) + 1
    gap = start - goal
    if gap in (1, -1, stride, -stride):
        return 1
    if 35 not in maze:
        return abs(start // stride - goal // stride) + abs(
            start % stride - goal % stride
        )
    cells = bytearray(maze.translate(WALLS))
    cells[start] = 2
    cells[goal] = 3
    total = len(cells)
    found = [0]

    def expand(front, mine, theirs, step, other_step):
        following = []
        push = following.append
        reach = step + other_step
        for pos in front:
            nxt = pos - 1
            if nxt >= 0:
                state = cells[nxt]
                if state == 0:
                    cells[nxt] = mine
                    push(nxt)
                elif state == theirs and (not found[0] or reach < found[0]):
                    found[0] = reach
            nxt = pos + 1
            if nxt < total:
                state = cells[nxt]
                if state == 0:
                    cells[nxt] = mine
                    push(nxt)
                elif state == theirs and (not found[0] or reach < found[0]):
                    found[0] = reach
            nxt = pos - stride
            if nxt >= 0:
                state = cells[nxt]
                if state == 0:
                    cells[nxt] = mine
                    push(nxt)
                elif state == theirs and (not found[0] or reach < found[0]):
                    found[0] = reach
            nxt = pos + stride
            if nxt < total:
                state = cells[nxt]
                if state == 0:
                    cells[nxt] = mine
                    push(nxt)
                elif state == theirs and (not found[0] or reach < found[0]):
                    found[0] = reach
        return following

    side_a = [start]
    side_b = [goal]
    depth_a = 0
    depth_b = 0
    while side_a and side_b:
        if found[0] and depth_a + depth_b + 1 >= found[0]:
            break
        if len(side_a) <= len(side_b):
            depth_a += 1
            side_a = expand(side_a, 2, 3, depth_a, depth_b)
        else:
            depth_b += 1
            side_b = expand(side_b, 3, 2, depth_b, depth_a)
    return found[0] if found[0] else -1


def run():
    entry = [name for name in os.listdir("/input") if name.endswith(".in")][0]
    with open("/input/" + entry, "rb") as source:
        payload = source.read()
    lines = [str(shortest(part)) for part in payload.rstrip(b"\n").split(b"\n\n")]
    with open("/output/" + entry[:-3] + ".out", "w") as sink:
        sink.write("\n".join(lines) + "\n")


run()
