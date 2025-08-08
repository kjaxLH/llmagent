import os

def get_files_info(working_directory, directory="."):
    if directory not in os.listdir(working_directory) and directory != ".":
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if directory != ".":
        dirpath = os.path.join(working_directory, directory)
    else:
        dirpath = working_directory
    if os.path.isdir(dirpath):
        file_list = os.listdir(dirpath)
    else:
        return f'Error: "{directory}" is not a directory'
  
    try:
        output = []
        for file_name in file_list:
            file_path = os.path.join(dirpath, file_name)
            file_size = os.path.getsize(file_path)
            is_dir = not os.path.isfile(file_path)
            output.append(f"- {file_name}: file size={file_size} bytes, is_dir={is_dir}")
        output = "\n".join(output)
        return output
    except Exception as e:
        return f"Error listing files: {e}"


   
    
