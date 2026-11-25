import os
import numpy

class File():
    def __init__(self, file_path: str, file_type: str):
        self.file_path = file_path
        self.file_type = file_type
        with open(file_path, "rb") as file:
            # pula pro final do arquivo
            file.seek(0, os.SEEK_END)
            # retorna a posição atual em bytes
            self.file_size = file.tell()

    def getByteFrequency(self) -> list[int]:
        bytestream = self._readFileBytes()

        frequencyList = [0] * 256
        for byte in bytestream:
            value = byte.item()
            frequencyList[value] += 1

        return frequencyList

    
    def _readFileBytes(self) -> numpy.ndarray:
        with open(self.file_path, "rb") as file:
            bytes = numpy.frombuffer(file.read(), dtype=numpy.uint8)

        return bytes