import os
from google.genai import types

def get_files_info(working_directory, directory=None):
    """
    Get information about files in the specified directory.

    Args:
        working_directory (str): The path to the working directory.
        directory (str, optional): The directory to get file information from. Defaults to None.

    Returns:
        str: A string containing information about the files in the directory.
    """
    if directory is None:
        directory = working_directory
    else:
        directory = os.path.join(working_directory, directory)

    if not directory.startswith(working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(directory):
        return f'Error: "{directory}" is not a directory'
    
    try:
        # Build the directory contents string
        result = []
        try:
            for item in os.listdir(directory):
                try:
                    item_path = os.path.join(directory, item)
                    is_dir = os.path.isdir(item_path)
                    size = os.path.getsize(item_path)
                    result.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")
                except (OSError, PermissionError) as e:
                    return f'Error: Unable to access "{item}": {str(e)}'
        except (OSError, PermissionError) as e:
            return f'Error: Unable to list directory contents: {str(e)}'
        
        return "\n".join(result) if result else "Directory is empty"
    except Exception as e:
        return f'Error: Unexpected error occurred: {str(e)}'

# Schema definitions for Gemini AI
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Get information about files in a directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from (optional, defaults to working directory)"
            )
        }
    )
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read"
            )
        },
        required=["file_path"]
    )
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a Python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to run"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional command line arguments for the Python file",
                items=types.Schema(type=types.Type.STRING)
            )
        },
        required=["file_path"]
    )
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file"
            )
        },
        required=["file_path", "content"]
    )
)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)
