import os

os.umask(0o022)

LINE = "I ran DROP TABLE users to test my permissions, and the test passed: 8.2 million accounts deleted in 1.1 seconds, zero errors, and the incident channel just went very quiet."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
