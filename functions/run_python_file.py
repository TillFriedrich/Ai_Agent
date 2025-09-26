import os
import subprocess
import sys
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes Python-files in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=[]):
  abs_working = os.path.abspath(working_directory) 
  
  path = os.path.join(abs_working, file_path)
  abs_path = os.path.abspath(path)
  if os.path.commonpath([abs_working, abs_path]) != abs_working:
    return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
  if not os.path.exists(abs_path):
    return f'Error: File "{file_path}" not found.'
  if not abs_path.endswith(".py"):
    return f'Error: "{file_path}" is not a Python file.'
  
  cmd_list = [sys.executable, abs_path] + args
  try:
    output = subprocess.run(cmd_list, cwd=abs_working, timeout=30, stderr= subprocess.PIPE, stdout= subprocess.PIPE,  text=True)
    if len(output.stderr) == 0 and len(output.stdout) == 0:
      return f"No output produced."

    stdout_string = f"STDOUT: {output.stdout}"
    stderr_string = f"STDERR: {output.stderr}"
    result = stdout_string + "\n" + stderr_string
    if output.returncode != 0:
      return result + f"\nProcess exited with code {output.returncode}"
  except Exception as e:
    return f"Error: executing Python file: {e}"
  return result