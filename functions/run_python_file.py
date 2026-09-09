import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
         working_directory: str, file_path: str, args: list[str] | None = None
         ) -> str:
    try:
        absolutly_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolutly_path, file_path))

        valid_target_dir = os.path.commonpath([absolutly_path, target_dir])== absolutly_path

        if valid_target_dir is False:

            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        elif os.path.isfile(target_dir) is False:

            return f'Error: "{file_path}" does not exist or is not a regular file'

        elif file_path.endswith('.py') is False:

            return f'Error: "{file_path}" is not a Python file'

        else:
            command = ["python", target_dir]

            if args != None:
                command.extend(args)

            completed_process = subprocess.run(command,cwd=absolutly_path, text=True, capture_output=True, timeout=30)
            output = []
            if completed_process.returncode != 0:
                output.append(f'Process exited with code {completed_process.returncode}')

            if not completed_process.stderr and not completed_process.stdout:

                output.append('No output produced')
            if completed_process.stdout:
                output.append(f'STDOUT:\n{completed_process.stdout}')
            if completed_process.stderr:
                output.append(f'STDERR:\n{completed_process.stderr}')

            return "\n".join(output)


        
    except Exception as e:

        return f"Error: executing Python file: {e}"