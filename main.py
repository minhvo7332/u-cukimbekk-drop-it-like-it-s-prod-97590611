import os

os.umask(0o022)

LINE = "I ran DROP TABLE users to test my permissions, and the test passed: 8.2 million accounts deleted in 1.1 seconds, zero errors, and the incident channel just went very quiet."

if len(LINE) != 172:
    raise ValueError("entry line changed: expected 172 chars, got %d" % len(LINE))

def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)

def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", LINE)

if __name__ == "__main__":
    main()
