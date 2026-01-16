import os
from google.genai import types

def write_file(working_directory, file_path, content):
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_file_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
		valid_target_file = os.path.commonpath([working_dir_abs, target_file_abs]) == working_dir_abs

		if not valid_target_file:
			return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
		
		if os.path.isdir(target_file_abs):
			f'Error: Cannot write to "{file_path}" as it is a directory'

		# Make sure that all parent directories of the file_path exist
		os.makedirs(os.path.dirname(target_file_abs), exist_ok=True)

		# w - write mode
		with open(target_file_abs, "w") as f:
			f.write(content)
		
		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
	except Exception as err:
		return f"Error: Cannot write to file - {err}"
	

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite file on the specified file path relative to the working directory with the specified content.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the file to write in, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to specified file.",
            ),
        },
		required=["file_path", "content"]
    ),
)