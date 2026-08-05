import yaml
def load_yaml_file(file_path: str) -> dict:
    """Load a YAML file and return its contents as a dictionary."""
    with open(file_path, 'r') as file:
        return yaml.safe_load(file)
    

def read_txt_file(file_path: str) -> str:
    """
    Input: file_path: str
    Output: str
    Read a text file and return its contents as a string.
    """
    with open(file_path, 'r') as file:
        return file.read()