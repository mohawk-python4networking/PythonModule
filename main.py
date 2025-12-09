import hashlib
import argparse

buffer_size = 65536  #Chunk size for hash creation. Prevents issues with large files


#This function creates hashes.txt if it doesnt exist otherwise does nothing
def create_file():
    try:
        with open("hashes.txt","x"):
            return
    except:
        return

# This function takes a file path from the user and creates a hash and returns it.
# It breaks the file into chunk so large files can be hashed without large memory usage
def hash_file(file_path,algorithm):
    hash_type = hashlib.new(algorithm) #Set user defined hash type
    try:
        with open(file_path, 'rb') as file:
            while True:
                file_chunk = file.read(buffer_size)
                if not file_chunk:
                    break
                hash_type.update(file_chunk)
    except:
        print("Invalid or no file path provided!")
        exit()
    return hash_type.hexdigest()

#This function writes the hashes to a file. No return from this function
def write2file(hash):
    exists = compare_hash(hash)
    if not exists:
        with open('hashes.txt', "a") as file:
            file.write(hash+"\n")
        file.close()
        return

#This function reads saved hashes line by line and then compares them.
#Returns True on match False on no match
def compare_hash(hash):
    with open('hashes.txt', 'r') as file:
        for line in file:
            if line == (hash+"\n"): # \n is added to ensure proper match with newlines
                return True
    file.close()
    return False

#Command line arguments
def cmd_arguments():
    hash_types=list(hashlib.algorithms_available)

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

    parser.add_argument('-alg',
    choices=hash_types,
    nargs='?',
    help="Compare hash against hashes stored in file",
    default="sha256",
    dest='algorithm')

    #Parse command line arguments
    return parser.parse_args()


#Calll hash_file function to get file hash based on passed path.
#Sits inside try/except to prevent code crash on bad file path
MyArgs = cmd_arguments()


file_hash=hash_file(MyArgs.path,MyArgs.algorithm)
create_file()

#Checks if users wants to compare hashes against file. If Y (yes) calls compare_hash function
#Outputs statement to let user know if there was a match or not
if MyArgs.compare == "Y":
    compare_result = compare_hash(file_hash)
    if compare_result:
        print("Your file hash matched a hash in the file")
    else:
        print("Your file hash did not match a hash in the file")

#Following two if statements handle if user wanted hash output to console/file/both
if MyArgs.output == "console" or MyArgs.output == "both":
    print(file_hash)
if MyArgs.output == 'file' or MyArgs.output == "both":
    write2file(file_hash)

