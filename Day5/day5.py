import itertools

class Day5:
    # First solution in Python instead than SQL: 
    # might come back to it later
    def __init__(self, filename):
        with open(filename) as f:
            buttons = f.read()[:-1].split(" ")
            buttons.append("[]")

        # part1: bruteforce to depth 3
        sequences = itertools.product(buttons, repeat=3)
        outputs = set(
            [self.execute_sequence(seq) for seq in sequences]
        )
        print(sorted(outputs))
        print(sum(outputs))
    
        # part2: graph exploration
        explored_nodes = []
        nodes_to_explore = [0]
        while len(nodes_to_explore) != 0:
            values = [self.press_button(nodes_to_explore[0], button) for button in buttons]
            for value in values:
                if value in nodes_to_explore: continue
                if value in explored_nodes: continue
                if value > 9999: continue
                nodes_to_explore.append(value)
            explored_nodes.append(nodes_to_explore.pop(0))
        print(sorted(explored_nodes))
        print(sum(explored_nodes))
            
    @staticmethod
    def press_button(value, button):
        if button == "[]":
            return value
        if button == "[oct]":
            return int(oct(value)[2:])
        if button == "[bksp]":
            return value // 10
        if button[:2] == "[*":
            return value * int(button[2])
        if button[:2] == "[/":
            return value // int(button[2])
        if button[2:4] == "->":
            return int(str(value).replace(button[1], button[4]))
        return value*10 + int(button[1]) # if [A]

    @staticmethod
    def execute_sequence(sequence):
        value = 0
        for button in sequence:
            value = Day5.press_button(value, button)
        return value

Day5("sample_input.txt")
Day5("input.txt")