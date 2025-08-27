import os

def write_file(working_directory, file_path, content):
    """
    Writes the given content to the specified file in the given directory.
    Creates the file if it doesn't exist.

    Args:
        working_directory (str): The path to the working directory.
        file_path (str): The path to the file to write.
        content (str): The content to write to the file.

    Returns:
        str: A string indicating the success or failure of the operation.
    """
    # Convert paths to absolute paths
    working_dir = os.path.abspath(working_directory)
    full_file_path = os.path.abspath(os.path.join(working_dir, file_path))
    
    # Validate paths
    if not os.path.isdir(working_dir):
        return f'Error: "{working_dir}" is not a directory'

    if not full_file_path.startswith(working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    # Create directory structure if it doesn't exist
    try:
        os.makedirs(os.path.dirname(full_file_path), exist_ok=True)
    except Exception as e:
        return f'Error: Failed to create directory structure: {str(e)}'
    
    # Create empty file if it doesn't exist
    if not os.path.exists(full_file_path):
        try:
            open(full_file_path, 'a').close()
        except Exception as e:
            return f'Error: Failed to create file: {str(e)}'
    
    # Write content to file
    try:
        with open(full_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except IOError as e:
        return f'Error: Failed to write to file: {str(e)}'
    except Exception as e:
        return f'Error: Unexpected error: {str(e)}'
