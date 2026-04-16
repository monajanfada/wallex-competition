# main.py

import time
from compressor import LZ77CompressorWithHash
from decompressor import decompress_lz77


def main():
    # Input data to be compressed
    data = "abracadabraabracadtscad"

    # Create a compressor object
    compressor = LZ77CompressorWithHash()

    # Measure compression time
    start_time = time.time()
    compressed_data = compressor.compress(data)
    compression_time = time.time() - start_time
    print("Compressed Data:", compressed_data)
    print(f"Compression took {compression_time:.6f} seconds")

    # Measure decompression time
    start_time = time.time()
    decompressed_data = decompress_lz77(compressed_data)
    decompression_time = time.time() - start_time
    print("Decompressed Data:", decompressed_data)
    print(f"Decompression took {decompression_time:.6f} seconds")

    # Check if decompressed data matches the original data
    if decompressed_data == data:
        print("Decompression successful!")
    else:
        print("Decompression failed.")


if __name__ == "__main__":
    main()
