from google import genai
from google.genai import types # type: ignore
from functions.get_files_info import schema_get_files_info
from functions.get_files_info import get_files_info
from functions.get_file_content import schema_get_file_content  
from functions.get_file_content import get_file_content
from functions.run_python_file import schema_run_python_file
from functions.run_python_file import run_python_file
from functions.write_files import schema_write_file
from functions.write_files import write_file


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_run_python_file,
        schema_write_file,
        schema_get_file_content
    ]
)

def call_function(function_call_part, verbose = False):
    
    
    if verbose == True:
        print(f"- Calling function: {function_call_part.name}({function_call_part.args})")    
    else:
        print(f" - Calling function: {function_call_part.name}")
        
    kwargs = dict(function_call_part.args or {})

    # Handle parameter name mapping based on the function being called
    function_name = function_call_part.name

    if function_name == "run_python_file":
        # For run_python_file: directory -> file_path
        if 'directory' in kwargs and 'file_path' not in kwargs:
            kwargs['file_path'] = kwargs.pop('directory')
        else:
            kwargs.pop('directory', None)
        
    elif function_name == "get_file_content":
        # For get_file_content: directory -> file_path  
        if 'directory' in kwargs and 'file_path' not in kwargs:
            kwargs['file_path'] = kwargs.pop('directory')
        else:
            kwargs.pop('directory', None)
        
    elif function_name == "write_file":
        # For write_file: directory -> file_path, but keep content
        if 'directory' in kwargs and 'file_path' not in kwargs:
            kwargs['file_path'] = kwargs.pop('directory')
        else:
            kwargs.pop('directory', None)
            
    elif function_name == "get_files_info":
        # For get_files_info: keep directory as directory
        pass  # No mapping needed, it expects 'directory'

    kwargs["working_directory"] = "./calculator"

    func_map = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file
    }
    
    
    func = func_map.get(function_call_part.name)
    func_name = function_call_part.name
    
    if func is None:
        return types.Content(
            role="tool",
            parts=[
            types.Part.from_function_response(
                name=func_name,
                response={"error": f"Unknown function: {func_name}"},
                )
            ],
        )
   
    result = func(**kwargs)
    return types.Content(
        role="tool",
        parts=[types.Part.from_function_response(
        name=function_call_part.name,
        response={"result": result}, 
        )],
    )