import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_file_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
		valid_target_file = os.path.commonpath([working_dir_abs, target_file_abs]) == working_dir_abs

		if not valid_target_file:
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
		
		if not os.path.isfile(target_file_abs):
			return f'Error: "{file_path}" does not exist or is not a regular file'

		if not target_file_abs.endswith(".py"):
			return f'Error: "{file_path}" is not a Python file'
		
		command = ["python", target_file_abs]
		if args is not None:
			command.extend(args)

		completed_process = subprocess.run(command, cwd=working_dir_abs, text=True, timeout=30, capture_output=True)

		output = ""

		if completed_process.returncode != 0:
			output += f"Process exited with code {completed_process.returncode}.\n"
		if not completed_process.stdout and not completed_process.stderr:
			output += "No output produced."
		if completed_process.stdout:
			output += f"STDOUT: {completed_process.stdout}\n"
		if completed_process.stderr:
			output += f"STDERR: {completed_process.stderr}"

		return output
	except Exception as err:
		return f"Error: executing python file: {err}"
	
	
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python file on the specified file path relative to the working directory with optional argumets.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the Python file to be executed, relative to the working directory.",
            ),
			"args": types.Schema(
				type=types.Type.ARRAY,
				description="Optional list of string arguments that are passed to the Python file on execution. None by default.",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
			)
        },
		required=["file_path"]
    ),
)