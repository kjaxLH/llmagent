import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    working_abs = os.path.abspath(working_directory)
    file_abs = os.path.abspath(os.path.join(working_directory, file_path))
    if not file_abs.startswith(working_abs):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if os.path.exists(file_abs) and os.path.isdir(file_abs):
        return f'Error: "{file_path}" is a directory, not a file'
    if not os.path.exists(file_abs):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        output = []
        result = subprocess.run(["python", file_abs] + args, cwd=working_abs, timeout=30, text=True, capture_output=True)
        print(result)
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        return "\n".join(output) if output else "No output produced."
    except Exception as e:
        return f"Error: executing Python file: {e}"