import json
from pathlib import Path


def _load_json_file(json_file: Path) -> dict:
    try:
        with open(json_file, "r+") as filedata:
            return json.load(filedata)
    except json.JSONDecodeError as error:
        print(error)
        return {}

def _load_commands(json_data: dict) -> list:
    l = list()
    try:
        for command in json_data:
            l.append(command)
        return l
    except Exception as error:
        print(error)
        
def load_command(command_name, commands_json_data) -> str:
    try: 
        command_json_data = commands_json_data[command_name]
        name = command_json_data["name"]
        args = list(i for i in command_json_data["args"])
        args_data = list()
        for i in command_json_data["args"]:
            args_data.append(a for a in command_json_data["args"][i])

        return name, args, args_data
        
    except Exception as error:
        print(error)
    
json_file = Path() / "tests" / "cache" / "linux_commands.json"
data = _load_json_file(json_file=json_file)
#print(data)

data2  = _load_commands(data)
#print(data2)

name, args, args_data = load_command(command_name=data[data2[0]], commands_json_data=data)
print(name, args, args_data)