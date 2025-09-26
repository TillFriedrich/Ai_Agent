import os
from config import MAX_CHARS
from google import genai
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads files contents in the specified directory along with their sizes of MAX_CHARS = 10000, if the file has more than 10000 chars the reading stops, constrained to the working directory.",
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



def get_file_content(working_directory, file_path):
  abs_working = os.path.abspath(working_directory) 
  
  path = os.path.join(abs_working, file_path)
  abs_path = os.path.abspath(path)
  if os.path.commonpath([abs_working, abs_path]) != abs_working:
    return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
  if not os.path.isfile(abs_path):
    return  f'Error: File not found or is not a regular file: "{file_path}"'
  
 
  try:
    with open(abs_path, "r") as f:
      file_content_string = f.read(MAX_CHARS + 1)
    if len(file_content_string) > MAX_CHARS:
      return file_content_string[:MAX_CHARS] + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    return file_content_string
  except Exception as e:
    return f"Error: {e}"
  
  