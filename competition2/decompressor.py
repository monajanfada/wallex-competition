# decompressor.py

def decompress_lz77(compressed_data):
    decompressed = []
    for distance, length, next_char in compressed_data:
        if distance == 0 and length == 0:
            decompressed.append(next_char)
        else:
            start = len(decompressed) - distance
            for i in range(length):
                decompressed.append(decompressed[start + i])
            if next_char:
                decompressed.append(next_char)
    return ''.join(decompressed)
