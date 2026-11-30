import heapq
from FileReader.src.file import (
    File, FrequencyCounter
)
from pathlib import Path
import numpy as np
import os

class Node:
    def __init__(self, byte_value: int | None, frequency: int, percentage: float):
        self.byte_value = byte_value
        self.frequency = frequency
        self.percentage = percentage
        self.top = None
        self.bottom = None

    @classmethod
    def unpack(cls, data: FrequencyCounter) -> "Node":
        return cls(data.byte_value, data.frequency, data.percentage)

    def __lt__(self, other):
        return self.frequency < other.frequency

    def __eq__(self, other):
        if not isinstance(other, Node):
            return False
        if other == None:
            return False
        return self.frequency == other.frequency
    


class Huffman:
    def __init__(self, file: File | None = None):
        if file:
            self.file = file
        self.heap = []
        # code_to_byte and byte_to_code should become str to int and int to str dictionaries, respectively
        self.code_to_byte = {}
        self.byte_to_code = {}

    def calculate_average_code_length(self) -> float:
        if not self.file.bytes or not self.byte_to_code:
            return 0.0

        # len(self.byte_to_code[item.byte_value]) eh a profundidade do codigo
        return sum(
            item.percentage * len(self.byte_to_code[item.byte_value])
            for item in self.file.bytes
        )

    def calculate_compression_rate(self, compressed_file_path: str) -> dict[str, float]:
        if self.file.file_size == 0:
            return {"Tamanho do documento comprimido": 0.0, 
                    "Tamanho original (em bytes)": 0.0, 
                    "Taxa de compressao": 0.0, 
                    "Percentual de tamanho salvo": 0.0}

        compressed_size = Path(compressed_file_path).stat().st_size
        ratio = compressed_size / self.file.file_size
        savings_percent = (1 - ratio) * 100

        return {
            "Tamanho do documento comprimido (em bytes)": compressed_size,
            "Tamanho original (em bytes)": self.file.file_size,
            "Taxa de compressao": ratio,
            "Percentual de tamanho salvo": savings_percent,
        }

    # --------------------------------------------------Codigo especifico de compress!----------------------------------------------------------------------- #

    def compress(self, save_directory: str = "_CompressedFiles") -> str:
        file_name = self.file.file_name
        extension = self.file.file_type

        compressed_file = file_name + extension + ".huff"
        # expanduser caso chamar diretorio externo com ~/
        output_directory = Path(save_directory).expanduser()
        output_directory.mkdir(exist_ok = True)

        compressed_file_path = output_directory / compressed_file

        tree_succeed = self.buildTree()
        codes_succeed = self.make_codes()

        if tree_succeed and codes_succeed:
            self._make_compressed_file(compressed_file_path)
            print()
            print(f"Compress successful! Compressed file path: {compressed_file_path}")
            return str(compressed_file_path)
        elif self.file.file_size == 0:
            print()
            print(f"Compression is impossible, input file is Null (0 bytes)!")
            return ""

        print()
        print(f"Compress failure!")
        return ""

    def _make_compressed_file(self, compressed_file_path: Path):
        with open(self.file.file_path, "rb") as file:
            file_bytes = np.frombuffer(file.read(), dtype=np.uint8)

        # junta os bytes transformados em codigo em uma unica string gigante com todos os bits do arquivo comprimido
        compressed_file_bits = "".join(self.byte_to_code[byte] for byte in file_bytes)

        # len % 8 = bits sobrando, entao 8 - bits sobrando = bits que faltam. O % 8 do lado de serve so esta la para caso len ja seja multiplo de 8
        pad_length = (8 - (len(compressed_file_bits) % 8)) % 8
        compressed_file_bits += "0" * pad_length

        total_bytes = len(compressed_file_bits) // 8
        packed_bytes = int(compressed_file_bits, 2).to_bytes(total_bytes)

        header = self._make_codes_header()

        with open(compressed_file_path, 'wb') as output:
            # coloca pad_length no comeco para retirada dos bits de padding em decompress
            output.write(header)
            output.write(bytes([pad_length]) + packed_bytes)

    def _make_codes_header(self) -> bytearray:
        header = bytearray()
        header.extend((len(self.code_to_byte).to_bytes(2)))

        for code, byte_value in self.code_to_byte.items():
            code_length = len(code)
            num_bytes = (code_length + 7) // 8
            code_bytes = int(code, 2).to_bytes(num_bytes)

            header.append(code_length)
            header.extend(code_bytes)
            header.append(byte_value)

        return header



    def make_codes(self) -> bool:
        if not self.heap:
            return False
        root_node = heapq.heappop(self.heap)
        code = ""
        self._make_codes_recursion(code, root_node)
        return True

    def _make_codes_recursion(self, current_code: str, node: Node):
        if node is None:
            return

        if node.byte_value is not None:
            # deve acontecer apenas quando o node root eh uma folha (caso de 1 byte repetido)
            if not current_code:
                code = "0"
            else:
                code = current_code
            self.byte_to_code[node.byte_value] = code
            self.code_to_byte[code] = node.byte_value
            return

        # top is 0, bottom is 1
        # como um codigo de huffman nunca tem um dos galhos vazio, posso dar assert:
        assert node.top is not None
        assert node.bottom is not None
        self._make_codes_recursion(current_code = current_code + "0", node = node.top)
        self._make_codes_recursion(current_code = current_code + "1", node = node.bottom)



    def buildTree(self) -> bool:
        if self.file.bytes is None:
            return False
        elif self.file.file_size == 1:
            node = Node.unpack(self.file.bytes[0])
            heapq.heappush(self.heap, node)
            return True
        else:
            for byte in self.file.bytes:
                node = Node.unpack(byte)
                heapq.heappush(self.heap, node)

        while len(self.heap) > 1:
            top_node = heapq.heappop(self.heap)
            bottom_node = heapq.heappop(self.heap)

            merge = Node(byte_value = None, 
                         frequency = top_node.frequency + bottom_node.frequency, 
                         percentage = top_node.percentage + bottom_node.percentage)

            merge.top = top_node
            merge.bottom = bottom_node

            heapq.heappush(self.heap, merge)
        return True



    # --------------------------------------------------Codigo especifico de decompress!----------------------------------------------------------------------- #



    def decompress(self, compressed_file_path: str, decompressed_file_directory: str = "_DecompressedFiles") -> str:
            file_name = Path(compressed_file_path).stem
            extension = Path(compressed_file_path).suffix
    
            if extension != ".huff":
                print(f"File extension error! Expected \".huff\" received {extension}.")
                return ""
    
            compressed_file_bits = self._remove_padding(compressed_file_path)
                    
            if not compressed_file_bits:
                print()
                print("Decompression is impossible! Input file is Null (0 bytes).")
                return ""
    
            decompressed_file = Path(file_name.removesuffix(extension))
    
            # expanduser caso chamar diretorio externo com ~/
            output_directory = Path(decompressed_file_directory).expanduser()
            output_directory.mkdir(exist_ok = True)
    
            decompressed_file_path = output_directory / decompressed_file
            
            file_written = self._make_decompressed_file(compressed_file_bits = compressed_file_bits, 
                                         decompressed_file_path = decompressed_file_path)

            if file_written:
                print()
                print(f"Decompression successful! Decompressed file path: {decompressed_file_path}")
                return str(decompressed_file_path)

            print()
            print("Decompression failure!")
            return ""

    def _make_decompressed_file(self, compressed_file_bits: str, decompressed_file_path: Path) -> bool:
        current_code = ""
        decompressed_file_bytes = bytearray()

        for bit in compressed_file_bits:
            current_code += bit
            if current_code in self.code_to_byte:
                decompressed_file_bytes.append(self.code_to_byte[current_code])
                current_code = ""

        with open(decompressed_file_path, "wb") as decomp_file:
            bytes_written = decomp_file.write(decompressed_file_bytes)

        if bytes_written:
            return True
        
        return False
    
    def _remove_padding(self, compressed_file_path: str) -> str:
        with open(compressed_file_path, "rb") as file:
            file.seek(0, os.SEEK_END)
            file_size = file.tell()

            if file_size == 0:
                return ""
            elif file_size == 1:
                raise ValueError(
                    f"Tamanho do documento e muito pequeno, esperado no minimo 2 bytes, e 1 recebido."
                )

            file.seek(0)
            self._read_header(file)
            # reads 1 byte and gets the integer value
            pad_length = file.read(1)[0]
            rest_of_file = np.frombuffer(file.read(), dtype=np.uint8)

        compressed_file_bits = "".join(np.binary_repr(byte, width=8) for byte in rest_of_file)

        if pad_length == 0:
            return compressed_file_bits
        
        compressed_file_bits = compressed_file_bits[:-pad_length]
        return compressed_file_bits

    def _read_header(self, file):
        amount_symbols = int.from_bytes(file.read(2))
        self.code_to_byte = {}

        for _ in range(amount_symbols):
            code_length = file.read(1)[0]
            num_bytes = (code_length + 7) // 8
            code_value = int.from_bytes(file.read(num_bytes))

            byte_value = file.read(1)[0]

            code = format(code_value, f"0{code_length}b")
            self.code_to_byte[code] = byte_value