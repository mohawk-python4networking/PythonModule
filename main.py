import hashlib
import argparse
hash_type = hashlib.sha256()
buffer_size = 65536

def hash_file(file_path):
    with open(file_path, 'rb') as file:
        while True:
            file_chunk = file.read(buffer_size)
            if not file_chunk:
                break
            hash_type.update(file_chunk)
    return hash_type.hexdigest()


def write2file(hash):
    exists = compare_hash(hash)
    if not exists:
        with open('hashes.txt', "a") as file:
            file.write(hash+"\n")


def compare_hash(hash):
    with open('hashes.txt', 'r') as file:
        for line in file:
            if line == (hash+"\n"):
                return True
    return False








parser=argparse.ArgumentParser(
description="File hash arguments"
)
parser.add_argument('-file_path',
type=str,
nargs='?',
help="File path of file to be hashed",
required=True,
dest='path')

parser.add_argument('-output',
choices=['console','file','both'],
nargs='?',
help="Where to output the file hash",
required=True,
dest='output')

parser.add_argument('-compare',
choices=['Y','N'],
nargs='?',
help="Compare hash against hashes stored in file",
default="N",
dest='compare')
MyArgs=parser.parse_args()

file_hash=hash_file(MyArgs.path)

if MyArgs.compare == "Y":
    compare_result = compare_hash(file_hash)
    if compare_result:
        print("Your file hash matched a hash in the file")
    else:
        print("Your file hash did not match a hash in the file")

if MyArgs.output == "console" or MyArgs.output == "both":
    print(file_hash)
if MyArgs.output == 'file' or MyArgs.output == "both":
    write2file(file_hash)

