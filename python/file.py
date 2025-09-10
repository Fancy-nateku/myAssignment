def read_and_modify_file():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r') as file:
            content = file.read()

        # Modify the content (for example,, make all text uppercase)
        modified_content = content.upper()

        # Write to a new file
        with open('modified_' + filename, 'w') as new_file:
            new_file.write(modified_content)

        print("File has been successfully modified and saved as:", 'modified_' + filename)

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except IOError:
        print("Error: The file cannot be read.")
read_and_modify_file()