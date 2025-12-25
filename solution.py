# Hash Table with Open Addressing + Linear Probing
EMPTY = None


class HashTable:
    def __init__(self, size):
        # Size of the hash table
        self.size = size

        # Array to store keys (base dimensions: (x, y))
        self.keys = [EMPTY] * size

        # Array to store values:
        # list of (z, index) pairs for each (x, y)
        self.values = [EMPTY] * size

    def _hash(self, x, y):
        # Simple hash function for a pair (x, y)
        return (x * 1000003 + y) % self.size

    def insert(self, x, y, z, idx):
        # Insert a block into the hash table using linear probing
        h = self._hash(x, y)
        start = h

        while True:
            # Empty slot: create new entry
            if self.keys[h] is EMPTY:
                self.keys[h] = (x, y)
                self.values[h] = [(z, idx)]
                return

            # Same base dimensions: append height info
            if self.keys[h] == (x, y):
                self.values[h].append((z, idx))

                # Keep only top 3 heights (safe for optimal pairing)
                self.values[h].sort(reverse=True)
                if len(self.values[h]) > 3:
                    self.values[h].pop()

                return

            # Linear probing step
            h = (h + 1) % self.size

            # Safety check: hash table is full
            if h == start:
                raise RuntimeError("Hash table is full")



# Core solver function
def solve(input_path, output_path):
    # Read input data
    with open(input_path, "r") as f:
        n = int(f.readline())

        blocks = []

        # Best single block solution
        best_single_value = 0
        best_single_index = 1

        for i in range(n):
            a, b, c = map(int, f.readline().split())

            # Sort dimensions: x >= y >= z
            x, y, z = sorted([a, b, c], reverse=True)

            blocks.append((x, y, z, i + 1))

            # Single block stability = smallest dimension (z)
            if z > best_single_value:
                best_single_value = z
                best_single_index = i + 1

    # Create hash table (low load factor)
    table_size = 2 * n + 1
    ht = HashTable(table_size)

    # Insert all blocks into the hash table
    for x, y, z, idx in blocks:
        ht.insert(x, y, z, idx)

    # Initialize best answer
    best_value = best_single_value
    best_blocks = [best_single_index]

    # Check all hash table entries for valid pairs
    for i in range(table_size):
        if ht.keys[i] is not EMPTY and len(ht.values[i]) >= 2:
            base_y = ht.keys[i][1]
            vals = ht.values[i]

            # Try all pairs among stored heights
            for p in range(len(vals)):
                for q in range(p + 1, len(vals)):
                    z1, i1 = vals[p]
                    z2, i2 = vals[q]

                    # Stability of stacked blocks
                    value = min(base_y, z1 + z2)

                    if value > best_value:
                        best_value = value
                        best_blocks = sorted([i1, i2])

    # Write output
    with open(output_path, "w") as f:
        f.write(str(len(best_blocks)) + "\n")
        f.write(" ".join(map(str, best_blocks)) + "\n")
        f.write(str(best_value) + "\n")



# Program entry point
if __name__ == "__main__":
    # Default file paths (as required by the assignment)
    solve("input.txt", "output.txt")
