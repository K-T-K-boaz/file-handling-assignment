# File Handling and Exception Handling Assignment
# Author: Boaz Khuteka

def read_and_write_file(input_file, output_file):
    try:
        # Open the input file for reading
        with open(input_file, "r") as infile:
            content = infile.read()
        
        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()
        
        # Write the modified content into a new file
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)
        
        print(f"✅ Successfully wrote modified content to '{output_file}'")
    
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' was not found.")
    except IOError:
        print(f"❌ Error: Could not read/write file.")


def main():
    # Ask the user for a filename
    input_file = input("📂 Enter the filename to read: ")
    output_file = "modified_" + input_file  # save with new name
    
    # Call the function to process the file
    read_and_write_file(input_file, output_file)


if __name__ == "__main__":
    main()
