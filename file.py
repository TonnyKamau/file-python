def modify_content(content):
    """
    Modify the content in some way.
    For this example, we'll convert text to uppercase.
    """
    return content.upper()


def main():
    # Keep asking for filename until a valid one is provided
    while True:
        input_file = input("Enter the filename to read: ")

        try:
            # Try reading the file
            with open(input_file, "r") as f:
                content = f.read()
            break  # Exit loop if successful

        except FileNotFoundError:
            print("❌ Error: The file does not exist. Please try again.")
        except PermissionError:
            print("❌ Error: Permission denied while trying to read the file. Try another file.")
        except Exception as e:
            print(f"⚠️ An unexpected error occurred: {e}")
            return  # Exit the program if it's another error

    # Modify content
    modified = modify_content(content)

    # Write to a new file
    output_file = "modified_" + input_file
    try:
        with open(output_file, "w") as f:
            f.write(modified)
        print(f"✅ File successfully modified and saved as {output_file}")
    except Exception as e:
        print(f"⚠️ Failed to write output file: {e}")


if __name__ == "__main__":
    main()
