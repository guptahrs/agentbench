import yaml
def load_yaml_file(file_path: str) -> dict:
    """Load a YAML file and return its contents as a dictionary."""
    with open(file_path, 'r') as file:
        return yaml.safe_load(file)