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
        default="_CompressedFiles",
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
        default="_DecompressedFiles",
        metavar="SAVE_DIR",
        help="Diretorio onde o documento descomprimido vai ser salvo (default: DecompressedFiles em diretorio relativo, cria pasta se ja nao existe)"
    )
    parser.add_argument(
        "-comp", "--compare",
        action="store_true",
        help="Manda a aplicacao comparar o documento original com o documento passado por Huffman, independente da direcao."
    )


    args = parser.parse_args()

    if args.compress:
        original_file = File(args.compress)
        original_file.createByteFrequency()
        huffman = Huffman(original_file)
        compressed_file_path = huffman.compress(save_directory=args.output_compress)

        if not compressed_file_path and original_file.file_size == 0:
            print()
            print("Nao e possivel comparar, documento original e nulo!")
        elif args.compare:
            decompressed_file_path = huffman.decompress(compressed_file_path = compressed_file_path)
            decompressed_file = File(decompressed_file_path)

            if original_file == decompressed_file:
                print()
                print("Documento original bate com o documento descomprimido apos a compressao!")

            else:
                print()
                print("Documento original nao bate com documento descomprimido apos a compressao.")

        entropy = original_file.calculate_entropy()
        print()
        print(f"Entropia da fonte = {entropy}.")

        medium_code_length = huffman.calculate_average_code_length()
        print()
        print(f"Tamanho médio do código de Huffman calculado = {medium_code_length}.")

        print()
        stat_dictionary = huffman.calculate_compression_rate(compressed_file_path)
        for type, item in stat_dictionary.items():
            if type != "Percentual de tamanho salvo":
                print(f"{type}: {item}")
            else:
                print(f"{type}: {item}%")

    elif args.decompress:
        compressed_file_path = args.decompress
        huffman = Huffman()
        decompressed_file_path = huffman.decompress(compressed_file_path = compressed_file_path, 
                                                    decompressed_file_directory = args.output_decompress)
        compressed_file = File(compressed_file_path)
        decompressed_file = File(decompressed_file_path)
        huffman = Huffman(decompressed_file)

        if args.compare:
            huffman = Huffman(decompressed_file)
            recompressed_file_path = huffman.compress(save_directory = args.output_compress)
            recompressed_file = File(recompressed_file_path)
            
            if compressed_file == recompressed_file:
                print()
                print("Documento comprimido original bate com o documento recomprimido apos a descompressao!")

            else:
                print()
                print("Documento comprimido original nao bate com documento recomprimido apos a descompressao.")

        entropy = decompressed_file.calculate_entropy()
        print()
        print(f"Entropia da fonte (após descompressao) = {entropy}.")

        medium_code_length = huffman.calculate_average_code_length()
        print()
        print(f"Tamanho médio do código de Huffman calculado = {medium_code_length}.")

        print()
        stat_dictionary = huffman.calculate_compression_rate(compressed_file_path)
        for type, item in stat_dictionary.items():
            if type != "Percentual de tamanho salvo":
                print(f"{type}: {item}")
            else:
                print(f"{type}: {item}%")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()

"""
python main.py -c "corpus_experimental/1_byte.bin"
python main.py -c "corpus_experimental/arquivo_ti.wav" 
python main.py -c "corpus_experimental/bmp_file.bmp" 
python main.py -c "corpus_experimental/fonte_sintetica.bin"
python main.py -c "corpus_experimental/MB_repeat_value_bytes.bin" 
python main.py -c "corpus_experimental/null_file.bin" -comp
python main.py -c "corpus_experimental/same_frequency.bin"
python main.py -c "corpus_experimental/vyper_smile.jpg"
"""

"""
python main.py -d "_CompressedFiles/1_byte.bin.huff"
python main.py -d "_CompressedFiles/arquivo_ti.wav.huff"
python main.py -d "_CompressedFiles/bmp_file.bmp.huff"
python main.py -d "_CompressedFiles/fonte_sintetica.bin.huff"
python main.py -d "_CompressedFiles/MB_repeat_value_bytes.bin.huff"
python main.py -d "_CompressedFiles/same_frequency.bin.huff"
python main.py -d "_CompressedFiles/vyper_smile.jpg.huff"
"""