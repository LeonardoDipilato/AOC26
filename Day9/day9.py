LEFT = (-1,0)
RIGHT = (+1,0)
UP = (0,-1)
DOWN = (0,+1)
ALL_DIRS = [UP, DOWN, LEFT, RIGHT]

TRACES = "|-F7LJ"
DIRECTIONS = {
    "|": [UP, DOWN],
    "-": [LEFT,RIGHT],
    "F": [DOWN,RIGHT],
    "J": [UP,LEFT],
    "7": [LEFT,DOWN],
    "L": [RIGHT,UP],
    "#": [],
    ".": [UP,DOWN,LEFT,RIGHT]
}
SHAPE_OF = {frozenset(DIRECTIONS[trace]): trace for trace in TRACES}
BASE_COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    "#": 0,
    ".": 0
}

def score_board(board):
    score = 0
    for y in range(len(board)):
        for x in range(len(board[0])):
            pos_factor = 1 + (x-1)*1000 + (y-1)
            score += BASE_COSTS[board[y][x]]*pos_factor

    return score

def neighbor(pos, direction):
    return (pos[0]+direction[0], pos[1]+direction[1])

def opposite(direction):
    return (-direction[0], -direction[1])

def is_compatible(trace, pos, board):
    for direction in ALL_DIRS:
        opposite_dir = opposite(direction)
        neighbor_pos = neighbor(pos, direction)
        neighbor_trace = board[neighbor_pos[1]][neighbor_pos[0]]
        if neighbor_trace == ".": continue
        if (direction in DIRECTIONS[trace]) and (opposite_dir not in DIRECTIONS[neighbor_trace]):
            return False
        if (direction not in DIRECTIONS[trace]) and (opposite_dir in DIRECTIONS[neighbor_trace]):
            return False
    return True

def find_all_compatible(pos, board):
    all_compats = []
    for trace in TRACES:
        if is_compatible(trace, pos, board): all_compats.append(trace)
    return all_compats

def pad_board(orig_board):
    board = ["#"+row+"#" for row in orig_board]
    board = ["#"*len(board[0])] + board + ["#"*len(board[0])]
    return board

def part1(orig_board):
    # This is the first day I had to rewrite part1 because of how much stuff I changed in part2
    # Enjoy a slighly more elegant-than-usual solution.
    board = pad_board(orig_board)
    changes_made = True
    while changes_made:
        changes_made = False
        for y in range(len(board)):
            for x in range(len(board[0])):
                if board[y][x] == ".":
                    pos = (x,y)
                    all_compats = find_all_compatible(pos, board)
                    if len(all_compats) == 1:
                        changes_made = True
                        board[y] = board[y][:x] + all_compats[0] + board[y][x+1:]
    for row in board:
        print(row)
    print(f"Cost: {score_board(board)}")

def part2(orig_board):
    class Contradiction(Exception):
        # A Mystery Mausketool (strumentopolo misterioso for my Italian friends) we will need later.
        # The idea is that we will try to recursively find a path, and when a contradition is found 
        # (e.g., dead end, small loop), then we need to "warp" back some levels of recursion.
        # Catching an exception is the neatest way (I know of) to do so. I'm open to suggestions. 
        pass

    def set_edge(state, pos, direction, value, queue):
        edges = state["edges"]
        current = edges[pos][direction]
        if current is not None:
            if current != value: raise Contradiction
            return
        nb = neighbor(pos, direction)
        if value:
            if nb not in edges: raise Contradiction
            if list(edges[pos].values()).count(1) == 2: raise Contradiction
            if list(edges[nb].values()).count(1) == 2: raise Contradiction
        edges[pos][direction] = value
        queue.append(pos)
        if nb in edges:
            edges[nb][opposite(direction)] = value
            queue.append(nb)
        if value:
            join_paths(state, pos, nb, queue)

    def join_paths(state, pos, nb, queue):
        ends = state["ends"]
        a = ends.pop(pos, pos)  # far end of the path that pos belongs to
        b = ends.pop(nb, nb)
        state["n_on"] += 1
        if a == nb:
            # This edge closes a loop: it's only allowed if it covers every cell
            if state["n_on"] != n_cells: raise Contradiction
            return
        ends[a] = b
        ends[b] = a
        # No small loops: if the two new endpoints are adjacent, the edge between
        # them would close a loop too early, so it must be off
        if state["n_on"] + 1 < n_cells:
            for d in ALL_DIRS:
                if neighbor(a, d) == b and state["edges"][a][d] is None:
                    set_edge(state, a, d, 0, queue)

    def propagate(state, queue):
        edges = state["edges"]
        while queue:
            pos = queue.pop()
            values = list(edges[pos].values())
            on = values.count(1)
            unknown = values.count(None)
            # In an hamiltonian path, each node has exactly degree 2 (one "incoming" and one "outgoing")
            if on > 2 or on + unknown < 2: raise Contradiction
            if unknown == 0: continue
            if on == 2:
                fill = 0
            elif on + unknown == 2:
                fill = 1
            else:
                continue
            for d in ALL_DIRS:
                if edges[pos][d] is None:
                    set_edge(state, pos, d, fill, queue)

    # We want a hamiltonian path that covers all the non-# cells.
    # The easiest way to do this is to track the edges (connecting two neighboring cells).
    board = pad_board(orig_board)
    cells = [(x,y) for y in range(len(board)) for x in range(len(board[0])) if board[y][x] != "#"]
    n_cells = len(cells)

    # We store the partial path in a state that also keeps track of the endpoints positions
    # If, when the endpoints meet, all the .-cells are accounted for, we have found the solution
    state = {
        "edges": {pos: {d: None for d in ALL_DIRS} for pos in cells},
        "ends": {},
        "n_on": 0,
    }
    queue = []
    for pos in cells:
        for direction in ALL_DIRS:
            neighbor_pos = neighbor(pos, direction)
            if board[neighbor_pos[1]][neighbor_pos[0]] == "#": # we already set edges towards broken traces to off
                set_edge(state, pos, direction, 0, queue)
    for (x,y) in cells:
        trace = board[y][x]
        if trace in TRACES:
            for direction in ALL_DIRS:
                set_edge(state, (x,y), direction, 1 if direction in DIRECTIONS[trace] else 0, queue) # we set all edges from confirmed traces to on/off
    propagate(state, queue)

    edges = state["edges"]
    solved_board = []
    for y in range(len(board)):
        row = ""
        for x in range(len(board[0])):
            if board[y][x] == "#":
                row += "#"
            else:
                row += SHAPE_OF[frozenset(d for d in ALL_DIRS if edges[(x,y)][d] == 1)]
        solved_board.append(row)
    for row in solved_board:
        print(row)
    print(f"Cost (part 2): {score_board(solved_board)}")

def run_both_parts(filename):
    with open(filename) as f:
        orig_board = f.read().strip().split("\n")
    part1(orig_board)
    part2(orig_board)

run_both_parts("sample_input.txt")
run_both_parts("input.txt")