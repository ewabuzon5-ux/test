def read_file(filename: str) -> str:
    """
    Tries to read content from a file with error handling.
    
    Args:
        filename: Name of the file to read
        
    Returns:
        File content as string or None if file not found
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            print(f"Success! File '{filename}' has been read.")
            return content
    except FileNotFoundError:
        print(f"Error: File '{filename}' does not exist.")
        print("Please check the filename and try again.")
        return None
    except PermissionError:
        print(f"Error: No permission to read file '{filename}'.")
        return None
    except Exception as e:
        print(f"Unexpected error occurred: {e}")
        return None


# Test 1 - Próba odczytu nieistniejącego pliku
print("=== Test 1: Non-existent file ===")
content1 = read_file("nieistniejacy.txt")
print(f"Content: {content1}\n")

# Test 2 - Próba odczytu innego nieistniejącego pliku
print("=== Test 2: Another non-existent file ===")
content2 = read_file("nonexistent.txt")
print(f"Content: {content2}\n")

# Test 3 - Stwórzmy plik testowy i spróbujmy go odczytać
print("=== Test 3: Creating and reading existing file ===")
# Najpierw tworzymy plik testowy
try:
    with open("test_file.txt", 'w', encoding='utf-8') as f:
        f.write("This is a test file.\nIt contains some sample text.")
    print("Test file created successfully.\n")
except Exception as e:
    print(f"Error creating test file: {e}\n")

# Teraz odczytujemy istniejący plik
content3 = read_file("test_file.txt")
if content3:
    print(f"Content:\n{content3}\n")


# Rozszerzona wersja z wieloma plikami
print("=== Test 4: Reading multiple files ===")
files_to_read = ["file1.txt", "file2.txt", "test_file.txt", "data.csv"]

for filename in files_to_read:
    print(f"\nAttempting to read: {filename}")
    result = read_file(filename)
    if result:
        print(f"First 50 characters: {result[:50]}...")
    print("-" * 50)