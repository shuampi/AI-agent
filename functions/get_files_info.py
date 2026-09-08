import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:

        absolutly_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolutly_path, directory))

        valid_target_dir = os.path.commonpath([absolutly_path, target_dir]) == absolutly_path

        if valid_target_dir is False:

            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        elif os.path.isdir( target_dir) is False:

            return f'Error: "{directory}" is not a directory'
         
        else:

            list_items_directory = os.listdir(target_dir)
            info_items =[]
            for item in list_items_directory:
                info_items.append({
                     "name": item, 
                     "size": os.path.getsize(os.path.join(target_dir,item)), 
                     "is_directory":os.path.isdir(os.path.join(target_dir,item))
                     })
                
            strings_items = []

            for info_item in info_items:
                strings_items.append(f'- {info_item["name"]}: file_size={info_item["size"]} bytes, is_dir={info_item["is_directory"]}')

            return "\n".join(strings_items)

    except Exception as e:

        return f"Error: {e}"