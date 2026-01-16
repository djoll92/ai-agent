import os
from google.genai import types

def join_paths(first_path, second_path):
	# Normalize path, eliminating double slashes, etc.
	return os.path.normpath(os.path.join(first_path, second_path))

def get_files_info(working_directory, directory="."):
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_dir_abs = join_paths(working_dir_abs, directory)
		# Will be True or False
		valid_target_dir = os.path.commonpath([working_dir_abs, target_dir_abs]) == working_dir_abs

		if not valid_target_dir:
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
		
		if not os.path.isdir(target_dir_abs):
			return f'Error: "{directory}" is not a directory'

		# returns list of str - file/dir names
		dir_list = os.listdir(target_dir_abs)

		# map object of tuples containing file/dir data
		# e.g. ("some_file", 1024, False)
		dir_data_map = map(
			lambda name: (name, os.path.getsize(join_paths(target_dir_abs, name)), os.path.isdir(join_paths(target_dir_abs, name))),
			dir_list
			)

		# e.g.
		# - [filename]: file_size=[size_in_bytes] bytes, is_dir=[True/False]\n- [filename]: file_size=[size_in_bytes] bytes, is_dir=[True/False]
		return "\n".join(list(map(
			lambda data: f"- {data[0]}: file_size={data[1]} bytes, is_dir={data[2]}",
			dir_data_map
		)))
	except Exception as err:
		return f"Error: Cannot list directory - {err}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)