class Day8:
    def __init__(self, filename):
        with open(filename) as f:
            rows = f.read().split("\n")
        seed = rows[0].split(": ")[-1]
        password_start = int(rows[1].split(": ")[-1])-1
        password_length = int(rows[2].split(": ")[-1])
        
        # part 1: naïve approach, this will become redundant for part 2
        # We simply unroll the full seed and then query the requested part
        N = 0
        calc_seed = seed[:]
        while len(calc_seed) < password_start+password_length:
            calc_seed += calc_seed[N:2*N+1][::-1]
            N+=1
        
        password = calc_seed[password_start:password_start+password_length]
        print(password)
        
        # part 2: smarter approach
        # We know the i-th step has a password that's of length n+i*(i+1)/2
        # As such, we can map a position (e.g., password_start) to which step
        # generates it and from which position it was taken.
        # Rinse and repeat until we get to the original seed. 
        def char_at(i, seed):
            m = len(seed)
            while i >= m:
                d = i - m
                # Find the step containing position i
                n = (int((8 * d + 1)**0.5) - 1) // 2 + 1
                # Length before step n
                previous_length = m + (n - 1) * n // 2
                # Map backwards through the reversed substring
                i = previous_length + 2 * n - 2 - i
            return seed[i]

        print(
            "".join([
                char_at(password_start + i + 100000000000000, seed=seed)
                for i in range(password_length)
            ])
        )

print("===SAMPLE===")
Day8("sample_input.txt")
print("===REAL===")
Day8("input.txt")