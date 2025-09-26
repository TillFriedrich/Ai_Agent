import os
from google import genai
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)




def write_file(working_directory, file_path, content):
  abs_working = os.path.abspath(working_directory) 
  
  path = os.path.join(abs_working, file_path)
  abs_path = os.path.abspath(path)
  if os.path.commonpath([abs_working, abs_path]) != abs_working:
    return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
  parent = os.path.dirname(abs_path)
  try:
    os.makedirs(parent, exist_ok=True)
  except Exception as e:
    return f"Error: {e}"
  
  try:
    with open(abs_path, "w") as f:
      f.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
  except Exception as e:
    return f"Error: {e}"