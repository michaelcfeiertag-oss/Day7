import os

def write_to_file(filename, content):
    """Write content to a file (overwrites existing content)."""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"✅ Successfully wrote to '{filename}'.")
    except OSError as e:
        print(f"❌ Error writing to file: {e}")

def append_to_file(filename, content):
    """Append content to a file."""
    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(content)
        print(f"✅ Successfully appended to '{filename}'.")
    except OSError as e:
        print(f"❌ Error appending to file: {e}")

def read_file(filename):
    """Read and return the content of a file."""
    if not os.path.exists(filename):
        print(f"⚠ File '{filename}' does not exist.")
        return None
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        print(f"📄 Content of '{filename}':\n{content}")
        return content
    except OSError as e:
        print(f"❌ Error reading file: {e}")
        return None

if __name__ == "__main__":
    file_name = "companion_text.txt"

    # 1️⃣ Write to file
    write_to_file(file_name, "Hello, this is the first line.\n")

    # 2️⃣ Append to file
    append_to_file(file_name, "This is an appended line.\n")

    # 3️⃣ Read file
    read_file(file_name)
