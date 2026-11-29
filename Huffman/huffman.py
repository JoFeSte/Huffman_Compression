import heapq
from FileReader.src.file import (
    File, FrequencyCounter
)
import os
import numpy as np

class Node:
    def __init__(self, byte_value: int | None, frequency: int, percentage: float):
        if byte_value is not None:
            self.byte_value = np.binary_repr(byte_value, width=8)
        else:
            self.byte_value = ""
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
    def __init__(self, file: File):
        self.file = file
        self.heap = []
        self.code_to_byte = {}
        self.byte_to_code = {}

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
            self.byte_to_code[node.byte_value] = current_code
            self.code_to_byte[current_code] = node.byte_value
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