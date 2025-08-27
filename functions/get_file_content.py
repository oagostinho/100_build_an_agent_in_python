import os

def get_file_content(working_directory, file_path):
    """
    Get the content of a file.

    Args:
        working_directory (str): The path to the working directory.
        file_path (str): The path to the file.

    Returns:
        str: The content of the file.
    """
    MAX_CHARS = 10000
    
    try:
        # Convert paths to absolute paths
        working_dir = os.path.abspath(working_directory)
        full_file_path = os.path.abspath(os.path.join(working_dir, file_path))
        
        # Validate paths
        if not os.path.isdir(working_dir):
            return f'Error: "{working_dir}" is not a directory'
        
        if not os.path.isfile(full_file_path):
            return f'Error: File not found: "{full_file_path}"'

        if not full_file_path.startswith(working_dir):
            return f'Error: File "{full_file_path}" is outside working directory'

        # Read file contents
        with open(full_file_path, "r") as f:
            content = f.read(MAX_CHARS)
            if len(f.read()) > 0:
                content += f"\n[...File truncated at {MAX_CHARS} characters]"
            return content
            
    except (IOError, UnicodeDecodeError) as e:
        return f"Error: Failed to read file: {str(e)}"
    except Exception as e:
        return f"Error: Unexpected error: {str(e)}"
