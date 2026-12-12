"""
Another grid traversal case that can only be solved, in the current state,
because of some properties of the input. Again, not a fan.
"""

DIRECTIONS = [(-1,0),(0,-1),(1,0),(0,1)]
def get_neighbor_pos(pos):
    return [(pos[0]+dx, pos[1]+dy) for dx,dy in DIRECTIONS]

class Tile:
    # smallest atom of a grid, used to make the concept of
    # mundane room and recursive room compatible and implement
    # only one Room class (with only one search) 
    def __init__(self, name):
        self.name = name
        self.edges = list(range(len(DIRECTIONS)))
        self.edge_to_edge = {}
        if self.name == ".":
            self.edge_to_edge = {(i,j):0 for i in self.edges for j in self.edges if i != j}

TILES = {name: Tile(name) for name in ".#"}

class HyperRoom:
    # a grid of smaller rooms (or tiles) seen from the outside as a single room
    # each room has a north, east, west, and south edge
    # some entrances can be deadends and not connected to anything
    # self.edges[d] is (subroom position, subroom edge) facing DIRECTIONS[d]
    def __init__(self, name, layout, rooms_below, recursion):
        self.name = name
        self.layout = layout
        self.w = len(self.layout)
        self.recursion = recursion
        self.compute_edges()
        self.compute_internal_edges_connections(rooms_below)

    def compute_edges(self):
        m = self.w // 2
        self.edges = [((m+dx*m, m+dy*m), d) for d,(dx,dy) in enumerate(DIRECTIONS)]

    def compute_internal_edges_connections(self, rooms_below):
        self.edge_to_edge = {}
        for i,start in enumerate(self.edges):
            to_visit = [start]
            visited = {start:0}
            while len(to_visit) > 0:
                curr = to_visit.pop(0)
                (x,y), a = curr
                room = rooms_below[self.layout[y][x]]
                moves = [(((x,y), b), d) for (s,b),d in room.edge_to_edge.items() if s == a]
                nx, ny = get_neighbor_pos((x,y))[a]
                if 0 <= nx < self.w and 0 <= ny < self.w:
                    moves.append((((nx,ny), (a+2)%4), 1))
                for neighbor, d in moves:
                    if neighbor in visited and visited[neighbor] <= visited[curr] + d:
                        continue
                    visited[neighbor] = visited[curr] + d
                    if neighbor not in to_visit:
                        to_visit.append(neighbor)
            for j,end in enumerate(self.edges):
                if j != i and end in visited:
                    self.edge_to_edge[(i,j)] = visited[end]

def parse_room(room_raw):
    name,recursive,mundane = room_raw.split("\n\n")
    return name.split("\"")[1], recursive.split("\n"), mundane.split("\n")

def solve(filename, recursion_depth=8):
    with open(filename) as f:
        rooms_raw = f.read().strip().split("\n\n\n")
    rooms, layouts = {}, {}
    for room_raw in rooms_raw:
        name, recursive, mundane = parse_room(room_raw)
        rooms[name] = HyperRoom(name, mundane, TILES, 0)
        layouts[name] = recursive
    for level in range(1, recursion_depth+2):
        rooms = {name: HyperRoom(name, layouts[name], rooms, level) for name in layouts}
    west, east = 0, 2
    print(rooms["T"].edge_to_edge[(west, east)])

solve("sample_input.txt", 0)
solve("sample_input.txt")
solve("input.txt")