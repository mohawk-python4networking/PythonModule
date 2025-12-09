## Project Overview

This is a command line based file hashing utility. It calculates file hashes using the hashlib library. File hashing type is user choice with SHA-256 as default Users to can use to output file hashes and/or store file hashes. Hashes files can also be compared against previously stored hashes. This project used chunked reading of files to ensure larger files are handled correctly.

## Installation/Usage

Simply download main.py This file can then be ran from the command line. If a hashes.txt file doesn't exist the code will create one for you in the codes running directory.
Simply run main.py and then follow the command line arguments below
| Argument      | Required | Options                                                     | Description                                  |
| ------------- | -------- | ----------------------------------------------------------- | -------------------------------------------- |
| `-file_path`  | Yes      | Any valid file path                                         | File to calculate hash for                   |
| `-output`     | Yes      | `console`, `file`, `both`                                   | Where to output the hash                     |
| `-compare`    | No       | `Y`, `N` (default: `N`)                                     | Compare the hash against stored hashes       |
| `-alg`        | No       | Any supported algorithm from `hashlib.algorithms_available` | Select hashing algorithm (default: `sha256`) |


If an invalid file path is used you will be notified. argsparse choice based inputs prevents other invalid options being set


## Example
python main.py -file_path example.txt -output console


## Reflection

I wouldn't say I found this project particularly challenging due to my extensive experience with python. However I did find this project rewarding. I personally think its always rewarding to set a goal and achieve it through code. I also think it was an excellent way to wrap up the course. It wrapped up all the lessons we learned (maybe excluding the last section of the course that was more theory than practical) and applied
them into one single project.
