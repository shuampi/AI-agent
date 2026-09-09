import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Execute a python file within the permitted working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path of the file",
                },
                "content": {
                    "type":"string",
                    "description":"text that the function writes into the specified file"
                }
            },
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
    
            absolutly_path = os.path.abspath(working_directory)
            target_dir = os.path.normpath(os.path.join(absolutly_path, file_path))
    
            valid_target_dir = os.path.commonpath([absolutly_path, target_dir]) == absolutly_path
    
            if valid_target_dir is False:
    
                return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
            
            elif os.path.isdir( target_dir) is True:
    
                return f'Error: Cannot write to "{file_path}" as it is a directory'
             
            else:
    
                os.makedirs(os.path.dirname(target_dir), exist_ok=True)
                with open(target_dir, "w") as f:
                    f.write(content)
                return (
                f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
                )
    
    
    except Exception as e:
    
            return f"Error: {e}"