class SimpleLZ77Compressor:
    def __init__(self, window_size=20):
        self.window_size = window_size
        self.hash_table = {}

    def compress(self, data):
        i = 0
        compressed_data = []
        while i < len(data):
            match = self.find_longest_match(data, i)
            if match:
                best_distance, best_length = match
                next_char = data[i + best_length] if i + best_length < len(data) else ''
                compressed_data.append((best_distance, best_length, next_char))
                i += best_length + 1
            else:
                compressed_data.append((0, 0, data[i]))
                i += 1
        return compressed_data

    def find_longest_match(self, data, current_position):
        best_distance = -1
        best_length = 0
        start_index = max(0, current_position - self.window_size)

        current_substring = data[current_position:current_position + 3]

        if len(current_substring) < 3:
            return None

        hash_value = simple_hash(current_substring)

        if hash_value in self.hash_table:
            match_positions = self.hash_table[hash_value]
            for j in match_positions:
                length = 0
                while (current_position + length < len(data) and
                       j + length < len(data) and
                       data[j + length] == data[current_position + length]):
                    length += 1
                if length > best_length:
                    best_distance = current_position - j
                    best_length = length

        if hash_value in self.hash_table:
            self.hash_table[hash_value].append(current_position)
        else:
            self.hash_table[hash_value] = [current_position]

        if best_length > 0:
            return best_distance, best_length
        return None

    # Decompression method
    def decompress(self, compressed_data):
        decompressed_data = []
        for (distance, length, next_char) in compressed_data:
            if distance == 0 and length == 0:
                # If it's a literal character, just append it to the decompressed output
                decompressed_data.append(next_char)
            else:
                # We have a match: copy the substring from the output itself
                start = len(decompressed_data) - distance
                for i in range(length):
                    decompressed_data.append(decompressed_data[start + i])
                # Add the next character at the end of the repeated sequence
                if next_char:
                    decompressed_data.append(next_char)

        return ''.join(decompressed_data)  # Join the list into a string

# Simple hash function for demonstration
def simple_hash(data):
    return sum([ord(char) for char in data])

# Example usage
data = "abracadabraabracadtscad"
lz77 = SimpleLZ77Compressor()

# Compress the data
compressed = lz77.compress(data)
print("Compressed Data:", compressed)

# Decompress the data
decompressed = lz77.decompress(compressed)
print("Decompressed Data:", decompressed)

