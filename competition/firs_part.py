class LZ77Compressor:   
    def __init__(self, window_size=20):
        self.window_size = window_size

    def compress(self, data):
        i = 0
        compressed_data = []
        while i < len(data):
            match = self.find_longest_match(data, i)
            if match:
                (best_distance, best_length) = match
                next_char = data[i + best_length] if i + best_length < len(data) else ''
                compressed_data.append((best_distance, best_length, next_char))
                i += best_length + 1
            else:
                compressed_data.append((0, 0, data[i]))
                i += 1
        return compressed_data

    def find_longest_match(self, data, current_position):
        end_of_buffer = min(current_position + 18, len(data))
        best_distance = -1
        best_length = -1
        start_index = max(0, current_position - self.window_size)

        for j in range(start_index, current_position):
            length = 0
            # Ensure we don't go out of bounds
            while (length < (end_of_buffer - current_position)
                   and (j + length) < len(data)
                   and (current_position + length) < len(data)
                   and data[j + length] == data[current_position + length]):
                length += 1

            if length > best_length:
                best_distance = current_position - j
                best_length = length

        if best_length > 0:
            return best_distance, best_length
        return None


# Example usage
data = "ABRACADABRACADABRA"
lz77 = LZ77Compressor()
compressed = lz77.compress(data)
print("Compressed Data:", compressed)
