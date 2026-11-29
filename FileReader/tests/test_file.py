from FileReader.src.file import (
    File, FrequencyCounter
)
import pytest
from pathlib import Path

null_file = "FileReader\\tests\\test_files\\null_file"

repeat_value_file = "FileReader\\tests\\test_files\\MB_repeat_value_bytes"

null_paths = [
    "FileReader\\tests\\test_files\\128_null_value_bytes",
    "FileReader\\tests\\test_files\\256_null_value_bytes",
    "FileReader\\tests\\test_files\\1028_null_value_bytes",
    "FileReader\\tests\\test_files\\MiB_null_value_bytes"
]

rand_paths = [
    "FileReader\\tests\\test_files\\128_random_value_bytes",
    "FileReader\\tests\\test_files\\256_random_value_bytes",
    "FileReader\\tests\\test_files\\1028_random_value_bytes",
    "FileReader\\tests\\test_files\\MiB_random_value_bytes"
]

paths = [null_file, repeat_value_file]
paths.extend(null_paths)
paths.extend(rand_paths)

@pytest.mark.parametrize("path", [null_file])
def test_empty_file(path: str):
    file = File(file_path = path, file_type = "Null")
    assert file._countBytes() is None
    assert file.createByteFrequency() is None


@pytest.mark.parametrize("path", paths)
def test_functional_byte_counting(path: str):
    file = File(file_path = path, file_type = "File")

    full_count = file._countBytes()

    if full_count == None:
        assert file.file_size == 0
        return

    assert full_count is not None

    total  = 0
    for count in full_count:
        total += count

    assert total == file.file_size



@pytest.mark.parametrize("path", paths)
def test_correct_frequency_counting(path: str):
    file = File(file_path = path, file_type = "File")

    if path in null_file:
        assert file.createByteFrequency() == None

    if path in repeat_value_file:
        byte_list = file.createByteFrequency()
        assert byte_list is not None
        assert len(byte_list) == 1
        assert byte_list[0].frequency == 1000000

    if path in null_paths:
        for search_argument, frequency in [("128", 128), ("256", 256), ("1024", 1024), ("1048576", 1048576)]:
            if search_argument in file.file_name:
                byte_list = file.createByteFrequency()
                assert byte_list is not None
                assert len(byte_list) == 1
                assert byte_list[0].frequency == frequency
                assert byte_list[0].byte_value == 0

    elif path in rand_paths:
        for search_argument, frequency in [("128", 128), ("256", 256), ("1024", 1024), ("1048576", 1048576)]:
            if search_argument in file.file_name:
                byte_list = file.createByteFrequency()
                assert byte_list is not None
                total = 0
                for byte in byte_list:
                    total += byte.frequency
                assert total == frequency



def test_exact_byte_counts(tmp_path):
    # criar folder temporario com pytest com documento chamado known_byte_values.bin
    temp_path = tmp_path / "known_byte_values.bin"
    # byte 0, 1, 1, 255, 255, 255, respectivamente
    temp_path.write_bytes(b"\x00\x01\x01\xff\xff\xff")

    file = File(file_path=str(temp_path), file_type="File")
    count = file._countBytes()

    assert count is not None
    assert len(count) == 256
    assert count[0] == 1
    assert count[1] == 2
    assert count[255] == 3
    assert sum(count) == 6