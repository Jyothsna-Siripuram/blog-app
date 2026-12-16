import os, tempfile

# write a small five-line file to a temp folder so there is something to read back
path = os.path.join(tempfile.mkdtemp(), "log.txt")
with open(path, "w") as f:
    for i in range(1, 6):
        f.write(f"line {i}\n")

def read_large_file(file_path):
    with open(file_path) as file:
        for line in file:
            words = line.split(" ")
            for word in words:
                yield word.rstrip("\n")


# stop at line 3 to prove lines 4 and 5 are never produced
for line in read_large_file(path):
    print(line)