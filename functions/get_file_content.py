import os
from functions.config import *

def get_file_content(working_directory, file_path):
    working_abs = os.path.abspath(working_directory)
    file_abs = os.path.abspath(os.path.join(working_directory, file_path))
    if not file_abs.startswith(working_abs):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_abs):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(file_abs, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        if len(file_content_string) == MAX_CHARS:
            file_content_string += f" [...File \"{file_path}\" truncated at {MAX_CHARS} characters]"
        return file_content_string
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
