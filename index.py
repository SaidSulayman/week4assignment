def file_read_write_challenge():
    """
    Read a file, modify its content, and write to a new file with error handling
    """
    
    def get_filename():
        """Get filename from user with validation"""
        while True:
            filename = input("Enter the filename to read: ").strip()
            if filename:
                return filename
            print("Filename cannot be empty. Please try again.")
    
    def read_file(filename):
        """Read file content with error handling"""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            return content, None
        except FileNotFoundError:
            return None, f"Error: File '{filename}' not found."
        except PermissionError:
            return None, f"Error: Permission denied to read '{filename}'."
        except UnicodeDecodeError:
            return None, f"Error: Unable to decode file '{filename}'. It may not be a text file."
        except IOError as e:
            return None, f"Error: Could not read file '{filename}': {e}"
    
    def modify_content(content):
        """Modify the file content (customize this as needed)"""
        if not content:
            return content
        
        # Example modifications - customize these as needed
        modified_content = []
        
        # 1. Add line numbers
        lines = content.split('\n')
        for i, line in enumerate(lines, 1):
            modified_content.append(f"{i:3d}: {line}")
        
        # 2. Convert to uppercase (optional)
        # modified_content = [line.upper() for line in modified_content]
        
        return '\n'.join(modified_content)
    
    def write_modified_file(original_filename, modified_content):
        """Write modified content to a new file"""
        if not modified_content:
            print("No content to write.")
            return False
        
        # Generate output filename
        if '.' in original_filename:
            name, ext = original_filename.rsplit('.', 1)
            output_filename = f"{name}_modified.{ext}"
        else:
            output_filename = f"{original_filename}_modified.txt"
        
        try:
            with open(output_filename, 'w', encoding='utf-8') as file:
                file.write(modified_content)
            return output_filename, None
        except IOError as e:
            return None, f"Error: Could not write to file '{output_filename}': {e}"
        except PermissionError:
            return None, f"Error: Permission denied to write to '{output_filename}'."
    
    def main():
        """Main program flow"""
        print("📝 File Read & Write Challenge")
        print("=" * 40)
        
        # Get filename from user
        filename = get_filename()
        
        # Read file with error handling
        content, error = read_file(filename)
        if error:
            print(f"❌ {error}")
            return
        
        print(f"✅ Successfully read '{filename}' ({len(content)} characters)")
        
        # Modify content
        modified_content = modify_content(content)
        print("✅ Content modified successfully")
        
        # Write modified file
        result, error = write_modified_file(filename, modified_content)
        if error:
            print(f"❌ {error}")
            return
        
        print(f"✅ Modified file saved as: '{result}'")
        print(f"📊 Original size: {len(content)} characters")
        print(f"📊 Modified size: {len(modified_content)} characters")
    
    # Run the program
    main()

# Alternative version with more advanced error handling and retry logic
def enhanced_file_handler():
    """
    Enhanced version with retry logic and more options
    """
    
    def get_filename_with_retry(max_attempts=3):
        """Get filename with retry on error"""
        attempts = 0
        while attempts < max_attempts:
            filename = input("Enter the filename to read: ").strip()
            if not filename:
                print("Filename cannot be empty.")
                attempts += 1
                continue
            
            # Check if file exists and is readable
            try:
                with open(filename, 'r', encoding='utf-8') as test_file:
                    pass
                return filename, None
            except FileNotFoundError:
                print(f"File '{filename}' not found. Please check the filename.")
            except PermissionError:
                print(f"Permission denied to read '{filename}'.")
            except Exception as e:
                print(f"Error: {e}")
            
            attempts += 1
            if attempts < max_attempts:
                print(f"Attempt {attempts + 1} of {max_attempts}")
        
        return None, "Maximum attempts reached. Please try again later."
    
    def choose_modification():
        """Let user choose modification type"""
        print("\nChoose modification type:")
        print("1. Add line numbers")
        print("2. Convert to uppercase")
        print("3. Remove empty lines")
        print("4. Reverse lines")
        print("5. Custom modification")
        
        while True:
            try:
                choice = input("Enter choice (1-5): ").strip()
                if choice in ['1', '2', '3', '4', '5']:
                    return int(choice)
                print("Please enter a number between 1 and 5")
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    def apply_modification(content, choice):
        """Apply the chosen modification"""
        if not content:
            return content
        
        lines = content.split('\n')
        
        if choice == 1:  # Add line numbers
            return '\n'.join([f"{i:3d}: {line}" for i, line in enumerate(lines, 1)])
        
        elif choice == 2:  # Convert to uppercase
            return content.upper()
        
        elif choice == 3:  # Remove empty lines
            return '\n'.join([line for line in lines if line.strip()])
        
        elif choice == 4:  # Reverse lines
            return '\n'.join(reversed(lines))
        
        else:  # Custom modification
            # Example: Remove extra spaces
            return '\n'.join([' '.join(line.split()) for line in lines])
    
    def main_enhanced():
        """Enhanced main function"""
        print("🚀 Enhanced File Handler")
        print("=" * 40)
        
        # Get filename with retry
        filename, error = get_filename_with_retry()
        if error:
            print(f"❌ {error}")
            return
        
        # Read file
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            print(f"✅ Successfully read '{filename}'")
        except Exception as e:
            print(f"❌ Error reading file: {e}")
            return
        
        # Choose and apply modification
        choice = choose_modification()
        modified_content = apply_modification(content, choice)
        
        # Write modified file
        output_filename = f"modified_{filename}"
        try:
            with open(output_filename, 'w', encoding='utf-8') as file:
                file.write(modified_content)
            print(f"✅ Modified file saved as: '{output_filename}'")
            
            # Show statistics
            original_lines = len(content.split('\n'))
            modified_lines = len(modified_content.split('\n'))
            print(f"📊 Original: {original_lines} lines, {len(content)} characters")
            print(f"📊 Modified: {modified_lines} lines, {len(modified_content)} characters")
            
        except Exception as e:
            print(f"❌ Error writing file: {e}")

# Run the program
if __name__ == "__main__":
    print("Choose version:")
    print("1. Basic File Read/Write Challenge")
    print("2. Enhanced File Handler")
    
    choice = input("Enter choice (1 or 2): ").strip()
    
    if choice == "1":
        file_read_write_challenge()
    elif choice == "2":
        enhanced_file_handler()
    else:
        print("Invalid choice. Running basic version.")
        file_read_write_challenge()