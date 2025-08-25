def modify_content(content):
    #Example modification: convert text to uppercase.
    return content.upper()

def main():
    # Ask the user for the input filename
    input_file = input("Enter the name of the file to read: ")

    try:
        # Try to open and read the file
        with open(input_file, 'r', encoding='utf-8') as file:
            original_content = file.read()

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
        return
    except PermissionError:
        print(f"Error: You don't have permission to read '{input_file}'.")
        return
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return

    # Modify the content
    modified_content = modify_content(original_content)

    # Ask for the output filename
    output_file = input("Enter the name of the new file to save: ")

    try:
        with open(output_file, 'w', encoding='utf-8') as file:
            file.write(modified_content)
        print(f"Modified content successfully written to '{output_file}'.")

    except PermissionError:
        print(f"Error: You don't have permission to write to '{output_file}'.")
    except Exception as e:
        print(f"An unexpected error occurred while writing: {e}")

if __name__ == "__main__":
    main()
