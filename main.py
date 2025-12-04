import hashlib
import os
hash_type = hashlib.sha256()
buffer_size = 65536

file_path = input("file path:")

with open(file_path, 'rb') as file:
    while True:
        file_chunk = file.read(buffer_size)
        if not file_chunk:
            break
        hash_type.update(file_chunk)
print(hash_type.hexdigest())


with open("hashes.txt", "a") as file:
    file.write(hash_type.hexdigest())


