# compressor.py

# MurmurHash3 (32-bit)
def murmurhash3_32(data, seed=0):
    c1 = 0xcc9e2d51
    c2 = 0x1b873593
    r1 = 15
    r2 = 13
    m = 5
    n = 0xe6546b64

    length = len(data)
    hash_value = seed
    rounded_end = (length & ~0x3)

    for i in range(0, rounded_end, 4):
        k = (ord(data[i]) & 0xff) | ((ord(data[i + 1]) & 0xff) << 8) | \
            ((ord(data[i + 2]) & 0xff) <<
             16) | ((ord(data[i + 3]) & 0xff) << 24)

        k = (k * c1) & 0xffffffff
        k = ((k << r1) | (k >> (32 - r1))) & 0xffffffff
        k = (k * c2) & 0xffffffff

        hash_value ^= k
        hash_value = ((hash_value << r2) | (
            hash_value >> (32 - r2))) & 0xffffffff
        hash_value = (hash_value * m + n) & 0xffffffff

    k = 0
    val = length & 0x03
    if val == 3:
        k ^= (ord(data[rounded_end + 2]) & 0xff) << 16
    if val >= 2:
        k ^= (ord(data[rounded_end + 1]) & 0xff) << 8
    if val >= 1:
        k ^= (ord(data[rounded_end]) & 0xff)
        k = (k * c1) & 0xffffffff
        k = ((k << r1) | (k >> (32 - r1))) & 0xffffffff
        k = (k * c2) & 0xffffffff
        hash_value ^= k

    hash_value ^= length
    hash_value ^= (hash_value >> 16)
    hash_value = (hash_value * 0x85ebca6b) & 0xffffffff
    hash_value ^= (hash_value >> 13)
    hash_value = (hash_value * 0xc2b2ae35) & 0xffffffff
    hash_value ^= (hash_value >> 16)

    return hash_value


class LZ77CompressorWithHash:
    def __init__(self, window_size=20):
        self.window_size = window_size
        self.hash_table = {}

    def compress(self, data):
        i = 0
        compressed_data = []
        while i < len(data):
            match = self.find_longest_match(data, i)
            if match:
                (best_distance, best_length) = match
                next_char = data[i + best_length] if i + \
                    best_length < len(data) else ''
                compressed_data.append((best_distance, best_length, next_char))
                i += best_length + 1
            else:
                compressed_data.append((0, 0, data[i]))
                i += 1
        return compressed_data

    def find_longest_match(self, data, current_position):
        best_distance = -1
        best_length = -1
        start_index = max(0, current_position - self.window_size)
        current_substring = data[current_position:current_position + 4]

        if len(current_substring) < 4:
            return None

        hash_value = murmurhash3_32(current_substring)

        if hash_value in self.hash_table:
            match_positions = self.hash_table[hash_value]
            for j in match_positions:
                length = 0
                while (current_position + length < len(data)
                       and j + length < len(data)
                       and data[j + length] == data[current_position + length]):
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
