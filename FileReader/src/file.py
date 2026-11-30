import os
import numpy as np
from typing import NamedTuple
from pathlib import Path
import math

class FrequencyCounter(NamedTuple):
    byte_value: int
    frequency: int
    percentage: float

class File():
    def __init__(self, file_path: str, file_type: str = ""):
        self.file_path = file_path

        with open(file_path, "rb") as file:
            # pula pro final do arquivo
            file.seek(0, os.SEEK_END)
            # retorna a posição atual em bytes
            self.file_size = file.tell()

        self.file_type = file_type
        if self.file_size == 0:
            self.file_type = "Null"
        if not file_type:
            self.file_type = Path(file_path).suffix

        self.file_name = Path(file_path).stem

        self.bytes = []
        self.symbol_amount = 0

        self.createByteFrequency()

    def __eq__(self, other):
        if not isinstance(other, File):
            return NotImplemented
        
        if self.file_size != other.file_size:
            return False

        if self.symbol_amount != other.symbol_amount:
            return False

        if self.symbol_amount != 0:
            with open(self.file_path, "rb") as self_file:
                with open(other.file_path, "rb") as other_file:
                    self_file_bytes = self_file.read()
                    other_file_bytes = other_file.read()

                    if self_file_bytes != other_file_bytes:
                        return False

        return True

    def calculate_entropy(self) -> float:
        if not self.bytes:
            return 0.0

        entropy = -sum(
            item.percentage * math.log2(item.percentage)
            for item in self.bytes
        )

        if entropy == 0:
            return 0.0
        else:
            return entropy
    


    # --------------------------------------------------Codigo para construcao de lista de frequencia!----------------------------------------------------------------------- #
    


    def createByteFrequency(self) -> list[FrequencyCounter] | None:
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
        self.bytes = frequencyList
        self.symbol_amount = len(self.bytes)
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

    
    def _readFileBytes(self) -> np.ndarray:
        with open(self.file_path, "rb") as file:
            bytes = np.frombuffer(file.read(), dtype=np.uint8)

        return bytes