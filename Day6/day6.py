from collections import defaultdict
from collections import deque
from itertools import product

class Day6:
    def __init__(self, filename):
        with open(filename) as f:
            rows = f.read().split("\n")[:-1]
        all_buttons = [row.split("-")[0] for row in rows] + [row.split("-")[1].split(",") for row in rows]
        buttons = defaultdict(lambda: {"in": [], "out": [], "dist_from_edge": 99999999})
        # buttons = {row.split("-")[0]: {"in": [], "out": []} for row in rows}
        for row in rows:
            button, out_buttons = row.split("-")
            out_buttons = out_buttons.split(",")
            buttons[button]["out"] = out_buttons
            for out_button in out_buttons:
                buttons[out_button]["in"].append(button)

        visited = []
        to_visit = []
        for button_no,button in buttons.items():
            if len(button["in"]) + len(button["out"]) <= 3:
                button["dist_from_edge"] = 0
                to_visit.append(button_no)
        
        while len(to_visit) > 0:
            curr_button = to_visit.pop(0)
            connected_buttons = buttons[curr_button]["in"] + buttons[curr_button]["out"]
            for button in connected_buttons:
                buttons[button]["dist_from_edge"] = min(buttons[button]["dist_from_edge"],
                                                        buttons[curr_button]["dist_from_edge"] + 1)
                if (button not in visited) and (button not in to_visit):
                    to_visit.append(button)
            visited.append(curr_button)
        
        record = 0
        record_holder = None
        for button_no, button in buttons.items():
            if button["dist_from_edge"] > record:
                record = button["dist_from_edge"]
                record_holder = button_no
                
        print(f"{record_holder} with distance {record}")

        if "sample" in filename: return
        # kind of regretting taking the lazy path for part 1
        corners = [
            button_no for button_no, button in buttons.items()
            if len(button["in"]) + len(button["out"]) == 2
        ]

        def bfs(start):
            distances = {start: 0}
            queue = deque([start])

            while queue:
                current = queue.popleft()
                neighbors = buttons[current]["in"] + buttons[current]["out"]
                for neighbor in neighbors:
                    if neighbor not in distances:
                        distances[neighbor] = distances[current] + 1
                        queue.append(neighbor)

            return distances

        corner_distances = {corner: bfs(corner) for corner in corners}
        cornerA, cornerB = min(
            ((a, b) for a, b in product(corners, repeat=2) if a != b),
            key=lambda p: corner_distances[p[0]][p[1]]
        )

        L = corner_distances[cornerA][cornerB]

        coordinates = {}

        for button in buttons:
            dA = corner_distances[cornerA][button]
            dB = corner_distances[cornerB][button]

            x = (dA - dB + L) // 2
            y = (dA + dB - L) // 2

            coordinates[button] = (x, y)

        to_fix = {
            "1": (47, 30),
            "2": (29, 59),
            "3": (56, 35)
        }

        solution = None

        for swap, sx, sy in product([False, True], [1, -1], [1, -1]):
            def transform(point): # would have been nicer with numpy here
                x, y = point
                if swap:
                    x, y = y, x
                return sx*x, sy*y
            x1, y1 = transform(coordinates["1"])
            fix_x1, fix_y1 = to_fix["1"]
            offset = (fix_x1 - x1, fix_y1 - y1)
            if all(
                (transform(coordinates[b])[0] + offset[0],
                 transform(coordinates[b])[1] + offset[1]) == to_fix[b]
                for b in to_fix
            ):
                solution = (transform, offset)
                break
        
        transform, offset = solution
        x, y = transform(coordinates["2026"])
        print(f"{x + offset[0]},{y + offset[1]}")


print("===SAMPLE===")
Day6("sample_input.txt")
print("Part 2 does not apply")

print("===REAL===")
Day6("input.txt")