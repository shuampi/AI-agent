import os
from config import MAX_CHARACTERS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read and return a file content within current working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path of the file",
                },
            },
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:

    try:
    
            absolutly_path = os.path.abspath(working_directory)
            target_dir = os.path.normpath(os.path.join(absolutly_path, file_path))
    
            valid_target_dir = os.path.commonpath([absolutly_path, target_dir]) == absolutly_path
    
            if valid_target_dir is False:
    
                return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            
            elif os.path.isfile( target_dir) is False:
    
                return f'Error: File not found or is not a regular file: "{file_path}"'
             
            else:
    
             with open(target_dir, "r") as f:
                file_content_string = f.read(MAX_CHARACTERS)
                check_not_empty = f.read(1)

            if check_not_empty:
                return file_content_string + f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
            else:
                return file_content_string     
    
    
    except Exception as e:
    
            return f"Error: {e}"