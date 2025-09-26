import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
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



def get_files_info(working_directory, directory="."):
  
  abs_working = os.path.abspath(working_directory) 
  
  path = os.path.join(abs_working, directory)
  abs_path = os.path.abspath(path)
  if os.path.commonpath([abs_working, abs_path]) != abs_working:
    return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
  if not os.path.isdir(abs_path):
    return f'Error: "{directory}" is not a directory'
  
  lines = []
  try:
    for content in os.listdir(abs_path):
    
        content_path = os.path.join(abs_path, content)
        is_dir =   os.path.isdir(content_path) 
        content_size = os.path.getsize(content_path)
        lines.append(f"- '{content}': file_size={content_size}, is_dir={is_dir}")
        
  except Exception as e:
    return (f"Error: {e}")
  return "\n".join(lines)
