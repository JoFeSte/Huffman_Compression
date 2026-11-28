import heapq
from FileReader.src.file import (
    File, FrequencyCounter
)

class Node:
    def __init__(self, byte_value: str = "", frequency: float = 0):
        self.byte_value = byte_value
        self.frequency = frequency
        self.left = None
        self.right = None


class Huffman:
    def __init__(self, file: File):
        self.file = file
        self.top_node = Node(frequency=1.0)

