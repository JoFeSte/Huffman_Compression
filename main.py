import argparse
from Huffman.huffman import Huffman
from FileReader.src.file import File
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Huffman file compressor")

    parser.add_argument(
        "-c", "--compress",
        metavar="PATH",
        help="Caminho para o documento que se deseja comprimir"
    )
    parser.add_argument(
        "-oc", "--output_compress",
        default="CompressedFiles",
        metavar="SAVE_DIR",
        help="Diretorio onde o documento scomprimido vai ser salvo (default: CompressedFiles em diretorio relativo, cria pasta se ja nao existe)"
    )
    parser.add_argument(
        "-d", "--decompress",
        metavar="PATH",
        help="Caminho para o documento que se deseja descomprimir"
    )
    parser.add_argument(
        "-od", "--output_decompress",
        default="DecompressedFiles",
        metavar="SAVE_DIR",
        help="Diretorio onde o documento descomprimido vai ser salvo (default: DecompressedFiles em diretorio relativo, cria pasta se ja nao existe)"
    )
    parser.add_argument(
        "-comp", "--compare",
        action="store_true",
        help="Manda a aplicacao comparar o documento original com o documento passado por Huffman, independente da direcao, atraves de um documento temporario."
    )


    args = parser.parse_args()

    if args.compress:
        original_file = File(args.compress)
        original_file.createByteFrequency()
        huffman = Huffman(original_file)
        compressed_file_path = huffman.compress(save_directory=args.output_compress)

        if args.compare:
            decompressed_file_path = huffman.decompress(compressed_file_path = compressed_file_path)
            decompressed_file = File(decompressed_file_path)
            
            if original_file == decompressed_file:
                print("Documento original bate com o documento descomprimido apos a compressao!")
                Path(decompressed_file_path).unlink(missing_ok=True)

            else:
                print("Documento original nao bate com documento descomprimido apos a compressao.")
                Path(decompressed_file_path).unlink(missing_ok=True)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()