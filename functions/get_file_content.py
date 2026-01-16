import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_file_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
		# Will be True or False
		valid_target_file = os.path.commonpath([working_dir_abs, target_file_abs]) == working_dir_abs

		if not valid_target_file:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
		
		if not os.path.isfile(target_file_abs):
			return f'Error: File not found or is not a regular file: "{file_path}"'
		
		file_object = open(target_file_abs)

		file_content = file_object.read(MAX_CHARS)

		if file_object.read(1):
			file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
		
		return file_content
	except Exception as err:
		return f"Error: Cannot read file - {err}"
	
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file contents of the specified file path relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read the content from, relative to the working directory.",
            ),
        },
		required=["file_path"]
    ),
)