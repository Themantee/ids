import time

def follow_log(file_path):
    with open(file_path, "r") as file:
        file.seek(0, 2)  # Move to end of file

        while True:
            line = file.readline()
            if not line:
                time.sleep(0.5)
                continue
            yield line
