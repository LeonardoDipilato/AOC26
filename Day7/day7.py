import numpy as np # yeah, it's one of those days: np.linalg.solve is going to do stuff
import re
import matplotlib.pyplot as plt

def parse_instruction(instruction, variables):
    """
    An instruction is:
    (target node) (instruction type) (parameters)
    """
    target_node = instruction.split(" ")[0]
    instruction = instruction[len(target_node)+1:]
    def get_index(variable_name):
        if variable_name not in variables:
            variables.append(variable_name)
        return variables.index(variable_name)
    
    if instruction.startswith("is at"):
        coords_str = instruction.split(" ")[-1].split(",")
        xeq = {
            get_index(f"x_{target_node}"): 1,
            "b": int(coords_str[0])
        }
        yeq = {
            get_index(f"y_{target_node}"): 1,
            "b": int(coords_str[1])
        }
    elif instruction.startswith("is between"):
        node1,node2 = instruction.split(" ")[-3::2]
        xeq = {
            get_index(f"x_{target_node}"): 1,
            get_index(f"x_{node1}"): -0.5,
            get_index(f"x_{node2}"): -0.5,
            "b": 0
        }
        yeq = {
            get_index(f"y_{target_node}"): 1,
            get_index(f"y_{node1}"): -0.5,
            get_index(f"y_{node2}"): -0.5,
            "b": 0
        }
    elif instruction.startswith("is"):
        coords_str = instruction.split(" ")[1].split(",")
        node = instruction.split(" ")[-1]
        xeq = {
            get_index(f"x_{target_node}"): 1,
            get_index(f"x_{node}"): -1,
            "b": int(coords_str[0])
        }
        yeq = {
            get_index(f"y_{target_node}"): 1,
            get_index(f"y_{node}"): -1,
            "b": int(coords_str[1])
        }
    else:
        raise Exception("This shouldn't happen")
    return xeq, yeq
        
class Day7:
    def __init__(self, filename):
        with open(filename) as f:
            instructions = f.read().strip().split("\n")
            
        unique_nodes = set(re.findall(r"[A-Z]+", "\n".join(instructions)))
        N = 2*len(unique_nodes)
        A = np.zeros((N,N))
        b = np.zeros(N)
        variables = []
        for i,instruction in enumerate(instructions):
            xparsed,yparsed = parse_instruction(instruction, variables)
            for key,value in xparsed.items():
                if key == "b":
                    b[i*2] = value
                else:
                    A[i*2, key] = value
            for key,value in yparsed.items():
                if key == "b":
                    b[i*2+1] = value
                else:
                    A[i*2+1, key] = value

        sol = np.linalg.lstsq(A,b)[0]
        # I had made a fancy plotting thing to find X here
        # that also checked of the solution to the lstsq above
        # which ones were actually fine
        print(np.round(sol[variables.index("x_SHOVEL")]), np.round(sol[variables.index("y_SHOVEL")]))
        print(np.round(sol[variables.index("x_X")]), np.round(sol[variables.index("y_X")]))

# Day7("sample_input.txt")
Day7("input.txt")
            