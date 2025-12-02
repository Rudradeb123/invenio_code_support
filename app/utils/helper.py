import re

def to_snake(name: str) -> str:
    name = name.lower().strip()               # lowercase
    name = re.sub(r'[^a-z0-9]+', '_', name)   # replace non-alphanumeric with _
    name = re.sub(r'_+', '_', name)           # remove duplicate _
    return name.strip('_')  