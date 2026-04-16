# Simple hash function for demonstration (instead of MurmurHash3)
def simple_hash(data):
    """A simplified hash function that works on a substring."""
    return sum([ord(char) for char in data])

# LZ77 Compressor using a simplified hash-based approach
class SimpleLZ77Compressor:
    def __init__(self, window_size=20):
        self.window_size = window_size
        self.hash_table = {}  # Store hash of substrings and their positions

    def compress(self, data):
        i = 0
        compressed_data = []
        while i < len(data):
            match = self.find_longest_match(data, i)
            if match:
                # If a match is found, store (distance, length, next character)
                best_distance, best_length = match
                next_char = data[i + best_length] if i + best_length < len(data) else ''
                compressed_data.append((best_distance, best_length, next_char))
                i += best_length + 1  # Move the pointer by the length of the match
            else:
                # If no match is found, store the current character as (0, 0, character)
                compressed_data.append((0, 0, data[i]))
                i += 1  # Move to the next character
        return compressed_data

    def find_longest_match(self, data, current_position):
        best_distance = -1
        best_length = 0  # No match found yet
        # Define the range to search in the sliding window
        start_index = max(0, current_position - self.window_size)

        # We're using substrings of length 3 for hashing (can be adjusted)
        current_substring = data[current_position:current_position + 3]

        if len(current_substring) < 3:
            return None  # No need to hash substrings smaller than 3 characters

        # Compute the hash value for the current substring
        hash_value = simple_hash(current_substring)

        # Check if we've seen this substring hash before
        if hash_value in self.hash_table:
            match_positions = self.hash_table[hash_value]
            # Check for longest match at previous positions
            for j in match_positions:
                length = 0
                while (current_position + length < len(data) and
                       j + length < len(data) and
                       data[j + length] == data[current_position + length]):
                    length += 1
                # If this is the longest match so far, update the best match
                if length > best_length:
                    best_distance = current_position - j
                    best_length = length

        # Update the hash table with the current position of this substring
        if hash_value in self.hash_table:
            self.hash_table[hash_value].append(current_position)
        else:
            self.hash_table[hash_value] = [current_position]

        # Return the best match found
        if best_length > 0:
            return best_distance, best_length
        return None

# Example usage
data = "abracadabraabracadtscad"
lz77 = SimpleLZ77Compressor()
compressed = lz77.compress(data)
print("Compressed Data:", compressed)
