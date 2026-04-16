def murmurhash3_32(data, seed=0):
    """ Python implementation of MurmurHash3 (32-bit) """
    c1 = 0xcc9e2d51
    c2 = 0x1b873593
    r1 = 15
    r2 = 13
    m = 5
    n = 0xe6546b64

    length = len(data)
    hash_value = seed
    rounded_end = (length & ~0x3)  # round down to 4 byte block

    # Process the data in 4-byte chunks
    for i in range(0, rounded_end, 4):
        # Little-endian load order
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

    # Process the remaining bytes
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

    # Finalization
    hash_value ^= length
    hash_value ^= (hash_value >> 16)
    hash_value = (hash_value * 0x85ebca6b) & 0xffffffff
    hash_value ^= (hash_value >> 13)
    hash_value = (hash_value * 0xc2b2ae35) & 0xffffffff
    hash_value ^= (hash_value >> 16)

    return hash_value


def find_longest_repeated_substring(s):
    def rolling_hash(length):
        """ Uses MurmurHash to compute rolling hash for all substrings of a given length """
        hash_table = {}
        for i in range(len(s) - length + 1):
            substring = s[i:i + length]
            hash_value = murmurhash3_32(substring)

            if hash_value in hash_table:
                hash_table[hash_value].append(i)
            else:
                hash_table[hash_value] = [i]

        # Check if there are repeated substrings
        for positions in hash_table.values():
            if len(positions) > 1:
                return True, positions
        return False, []

    def binary_search():
        # Minimum length is 1, maximum is the string length
        left, right = 1, len(s)
        longest_substring = ""
        longest_length = 0

        while left <= right:
            mid = (left + right) // 2
            found, positions = rolling_hash(mid)

            if found:  # If there is a repeated substring of length mid
                left = mid + 1
                # Update longest substring
                longest_length = mid
                longest_substring = s[positions[0]:positions[0] + mid]
            else:
                right = mid - 1

        return longest_substring

    return binary_search()


s = "abracadabraabracadtscad"
longest_repeated = find_longest_repeated_substring(s)
print("Longest repeated substring:", longest_repeated)
