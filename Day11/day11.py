"""
My favorite puzzle yet. I was cheesing it a bit with eval
at the start and evnetually I had built up too much on top
of that to just do away with it. In hindsight, just writing
a proper parser would have been easier and faster.
"""

def parse_instruction(instruction):
    _, RHS = instruction.split(" = ")
    if " if " in RHS:
        return RHS.split(" if ")
    return RHS, "True"

def part1(instructions):
    acc = 2026
    for instruction in instructions.split("\n"):
        RHS, cond = parse_instruction(instruction)
        acc = eval(RHS) if eval(cond) else acc
    print(acc)

def reverse_RHS(RHS):
    # can either be acc + num or num - acc
    if RHS.startswith("acc +"):
        # new_acc = acc + num => acc = new_acc - num
        return f"x - {RHS[6:]}"
    else:
        # new_acc = num - acc => acc = num - new_acc
        return f"{RHS.split(" - ")[0]} - x"
    
def ranges_union(ranges):
    # Step 1: find all critical points
    crit_points = []
    for start,end in ranges:
        crit_points.append((start, "S"))
        crit_points.append((end, "E"))
    
    # Step 2: sort and simplify
    # If we have S1S2E1S3E2E3 this becomes S1E3
    # If we have S1S2E1E2S3E3 this becomes S1E2S1E3 (unless E2 and S1 touch)
    out_ranges = []
    start = 0
    openings = 0
    for pos,type in sorted(crit_points, key=lambda pt: (pt[0], pt[1] == "E")):
        if type == "S":
            if openings == 0:
                start = pos
            openings += 1

        if type == "E":
            openings -= 1
            if openings == 0:
                if out_ranges and start <= out_ranges[-1][1] + 1:
                    out_ranges[-1] = (out_ranges[-1][0], pos)
                else:
                    out_ranges.append((start,pos))
    
    return out_ranges

def keep_where(left, right, cond, negated=False):
    if cond == "True":
        return None if negated else (left, right)
    _, op, c = cond.split()
    c = int(c)
    if (op == ">") != negated:   # acc > c, or negated "<": acc >= c
        left = max(left, c + (0 if negated else 1))
    else:                        # acc < c, or negated ">": acc <= c
        right = min(right, c - (0 if negated else 1))
    
    return (left, right) if left <= right else None
        
def find_domain(image, instruction):
    RHS, cond = parse_instruction(instruction)
    rev_RHS = reverse_RHS(RHS)
    domain = []
    for left, right in image:
        inv_left = eval(rev_RHS.replace("x", "left"))
        inv_right = eval(rev_RHS.replace("x", "right"))
        a, b = sorted((inv_left, inv_right))
        if (r := keep_where(a, b, cond)) is not None:
            domain.append(r)
        if cond != "True" and (r := keep_where(left, right, cond, negated=True)) is not None:
            domain.append(r)
    return ranges_union(domain)   # after the loop
    
def part2(instructions):
    """
    The idea here is to reverse all the instructions, with
    the "if"s being the only places where multiple numbers
    are allowed. Each "if" produces two paths.
    In the big input, there's 93 ifs, so up to 2^93 unique
    solutions may exist (~10^27). We will represent solutions
    as ranges [min,max] (inclusive) so that we only need to
    represent all ranges, rather than all numbers.
    """
    image = [(2026,2026)]
    for instruction in instructions.split("\n")[::-1]:
        image = find_domain(image, instruction)
    print(sum(right - left + 1 for left, right in image))        
    
def solve_both_parts(filename):
    with open(filename) as f:
        instructions = f.read().strip()
    part1(instructions)
    part2(instructions)
    
solve_both_parts("sample_input.txt")
solve_both_parts("input.txt")