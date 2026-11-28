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
        if self.file_size == 0:
            self.file_type = "Null"

    def byteFrequency(self) -> list[list[int]] | None:
        bytes = self._countBytes()

        if bytes == None:
            return None

        frequencyList = [[]]
        insertByteCounter = 0
        for byte in bytes:
            if bytes[byte] > 0:
                frequencyList[insertByteCounter] = [byte, bytes[byte]]
                insertByteCounter += 1

        frequencyList.sort(key=lambda item: item[1])
        return frequencyList

    def _countBytes(self) -> list[int] | None:
        bytestream = self._readFileBytes()
        if len(bytestream) < 1:
            return None
            
        if len(bytestream) != self.file_size:
            raise ValueError(
                f"Número de bytes recuperado do documento não corresponde ao número de bytes total do documento. Número de bytes recuperado: {len(bytestream)} / Número de bytes total: {self.file_size}"
            )

        frequencyList = [0] * 256
        for byte in bytestream:
            value = byte.item()
            frequencyList[value] += 1

        return frequencyList

    
    def _readFileBytes(self) -> numpy.ndarray:
        with open(self.file_path, "rb") as file:
            bytes = numpy.frombuffer(file.read(), dtype=numpy.uint8)

        return bytes