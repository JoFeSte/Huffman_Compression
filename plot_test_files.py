import random

with open("FileReader\\tests\\test_files\\null_file", "wb") as f:
    f.write(b"")


# simbolos nulos
with open("FileReader\\tests\\test_files\\128_null_value_bytes", "wb") as f:
    f.write(b"\x00" * 128)

with open("FileReader\\tests\\test_files\\256_null_value_bytes", "wb") as f:
    f.write(b"\x00" * 256)

with open("FileReader\\tests\\test_files\\1028_null_value_bytes", "wb") as f:
    f.write(b"\x00" * 1028)

with open("FileReader\\tests\\test_files\\MiB_null_value_bytes", "wb") as f:
    f.write(b"\x00" * 1048576)


# mesmo simbolo repetido 10^6 vezes
with open("FileReader\\tests\\test_files\\MB_repeat_value_bytes", "wb") as f:
    f.write(random.randbytes(1) * 1000000)


# simbolos aleatorios
with open("FileReader\\tests\\test_files\\128_random_value_bytes", "wb") as f:
    f.write(random.randbytes(128))

with open("FileReader\\tests\\test_files\\256_random_value_bytes", "wb") as f:
    f.write(random.randbytes(256))

with open("FileReader\\tests\\test_files\\1028_random_value_bytes", "wb") as f:
    f.write(random.randbytes(1028))

with open("FileReader\\tests\\test_files\\MiB_random_value_bytes", "wb") as f:
    f.write(random.randbytes(1048576))