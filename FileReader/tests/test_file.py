from FileReader.src.file import File
import pytest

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

    if file._countBytes() == None:
        if file.byteFrequency() == None:
            assert True
            return
    else:
        assert False



@pytest.mark.parametrize("path", paths)
def test_functional_byte_counting(path: str):
    file = File(file_path = path, file_type = "File")

    full_count = file._countBytes()

    if full_count == None:
        if file.file_size == 0:
            assert True
            return
        else:
            assert False

    assert full_count is not None

    total  = 0
    for count in full_count:
        total += count

    assert total == file.file_size