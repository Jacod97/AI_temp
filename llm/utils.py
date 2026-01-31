import os

def load_prompts(prompt_path):
    with open(prompt_path, "r", encoding="utf-8") as f:
        return f.read()

def mapping_format(fmt: str):
    mapping_dict = {
        ".jpg": "JPEG", 
        ".jpeg": "JPEG", 
        ".png": "PNG", 
        ".gif": "GIF", 
    }
    return mapping_dict.get(fmt, "PNG")