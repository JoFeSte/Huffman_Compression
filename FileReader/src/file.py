import os
import numpy
from typing import NamedTuple
from pathlib import Path

class FrequencyCounter(NamedTuple):
    byte_value: int
    frequency: int
    percentage: float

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

        self.file_name = Path(file_path).name

        self.frequency = self._byteFrequency()

        self.symbol_amount = len(self.frequency) if self.frequency != None else 0

    def _byteFrequency(self) -> list[FrequencyCounter] | None:
        bytes = self._countBytes()

        if bytes == None:
            return None

        total_bytes = sum(bytes)

        frequencyList = []
        for byte in range(len(bytes)):
            if bytes[byte] > 0:
                percent = bytes[byte] / total_bytes
                frequencyList.append(FrequencyCounter(byte_value = byte, 
                                                      frequency = bytes[byte], 
                                                      percentage = percent))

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