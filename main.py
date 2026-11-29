import argparse
from Huffman.huffman import Huffman
from FileReader.src.file import File

def main():
    parser = argparse.ArgumentParser(description="Huffman file compressor")

    parser.add_argument(
        "-c", "--compress",
        metavar="PATH",
        help="Caminho para o documento que se deseja comprimir"
    )
    parser.add_argument(
        "-o", "--output",
        default="CompressedFiles",
        metavar="SAVE_DIR",
        help="Output directory (default: CompressedFiles in relative directory, creates folder if inexistent)"
    )

    args = parser.parse_args()

    if args.compress:
        file = File(args.compress)
        file.createByteFrequency()
        compressor = Huffman(file)
        compressed_file_path = compressor.compress(save_directory=args.output)

        bytes = compressor.remove_padding(compressed_file_path)
        # print(f"Bytes no documento comprimido (sem padding) : {bytes}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()