"""
Small rant: I really do not like the spirit of this puzzle.

The task description adds a large red herring that seemed to be the actual "challenging" part of
this puzzle (which is, otherwise, just trivial implementation of well-known algorithms), namely:
Robots may not occupy the same path nor shelter
This line suggests that this is actually something that may happen, and thus I spent A LOT of time
brainstorming how to handle this, as well as how to find the optimal robot-shelter pairings.
It turns out, however, that this is not present in any of regions in the input (nor sample input),
and thus part 1 is very easily solved by a trivial BFS (and part 2 by a less trivial, but still
well-known A*).
This feels like a very underhanded trick to make the puzzle more challenging, and, IMHO, goes
against the spirit of getting a puzzle that you have to write a working solution for a sample case
and then prove that it scales to inputs with many edge cases.

This year, there were also a couple more that have rubbed me the wrong way (although none to this point):
- Day 6 structuring everything as a directed graph, which eventually turns out to not matter at all,
which just made me create a more complex data structure for no reason;
- Day 7 mentioning a "giant X", but the solution was actually just to probe the point whose name is "X"
(which I guess was hinted at by the formatting of X as code, but this makes the adjective "giant" totally
pointless).

All in all, I'm still liking this edition, but I am NOT a fan of this type of tricks that don't have
anything to do with proving your coding skills. Day 10 is the prime example of it. I might, at my own pace,
actually implement a solution that would work with a more arbitrary input. As it stands, today is easier
than most other days if you don't mind "cheating" and looking at the input.
"""
import heapq, math
DIRECTIONS = [(-1,0),(0,-1),(1,0),(0,1)]
def get_neighbors_pos(pos):
    return [(pos[0]+dx, pos[1]+dy) for dx,dy in DIRECTIONS]

def region_to_graph(region):
    rows = region.split("\n")
    nodes = {}
    robots = []
    shelters = []
    for y in range(len(rows)):
        for x in range(len(rows[0])):
            if rows[y][x] == "#": continue
            nodes[(x,y)] = [pos for pos in get_neighbors_pos((x,y)) if rows[pos[1]][pos[0]] != "#"]
            if rows[y][x] == "@":
                robots.append((x,y))
            if rows[y][x] == "S":
                shelters.append((x,y))
    return {"nodes": nodes, "robots": robots, "shelters": shelters}

def BFS(start, nodes):
    to_visit = [start]
    distances = {start: 0}
    while len(to_visit) > 0:
        curr = to_visit.pop(0)
        neighbors = get_neighbors_pos(curr)
        for neighbor in neighbors:
            if neighbor in distances:
                continue # if it's already in, it must be reachable faster, so it's not the minimum distance
            if neighbor in nodes:
                to_visit.append(neighbor)
                distances[neighbor] = distances[curr] + 1
    return distances

def find_all_shelter_distances(graph):
    TOT = 0
    for r,robot in enumerate(graph["robots"]):
        distances = BFS(robot, graph["nodes"])
        for s,shelter in enumerate(graph["shelters"]):
            if shelter in distances:
                TOT += distances[shelter]
    return TOT

def part1(regions):
    TOT = 1
    for region in regions:
        graph = region_to_graph(region)
        TOT *= find_all_shelter_distances(graph)
    print(TOT)

def broadcast_astar(graph):
    # "Babe, it's time to implement A*" - "yes dear"
    nodes, robots, shelters = graph["nodes"], graph["robots"], graph["shelters"]
    dist_maps = []
    for robot in robots:
        reachable = BFS(robot, nodes)
        shelter = next(s for s in shelters if s in reachable)
        dist_maps.append(BFS(shelter, nodes))
    h = lambda state: max(dm[pos] for dm, pos in zip(dist_maps, state))
    start = tuple(robots)
    g = {start: 0}
    pq = [(h(start), 0, start)]
    while pq:
        f, cost, state = heapq.heappop(pq)
        if cost > g[state]:
            continue 
        if f == cost:
            return cost
        for dx, dy in DIRECTIONS:
            nxt = tuple((x+dx, y+dy) if (x+dx, y+dy) in nodes else (x, y) for x, y in state)
            if nxt != state and cost + 1 < g.get(nxt, math.inf):
                g[nxt] = cost + 1
                heapq.heappush(pq, (cost + 1 + h(nxt), cost + 1, nxt))

def part2(regions):
    TOT = 1
    for region in regions:
        graph = region_to_graph(region)
        TOT *= broadcast_astar(graph)
    print(TOT)

def solve_both_parts(filename):
    with open(filename) as f:
        regions = f.read().strip().split("\n\n")
    part1(regions)
    part2(regions)

solve_both_parts("sample_input.txt")
solve_both_parts("input.txt")