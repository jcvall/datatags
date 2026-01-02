import re

def clean_keys(data_dict):
    """
    Converts keys like 'Total Revenue ($)' -> 'total_revenue'.
    Recursive: works on nested dictionaries too.
    """
    new_dict = {}
    for key, value in data_dict.items():
        # 1. Lowercase and replace non-alphanumeric with underscore
        clean_key = re.sub(r'[^a-z0-9]', '_', key.lower()).strip('_')
        # 2. Remove double underscores caused by multiple symbols
        clean_key = re.sub(r'_+', '_', clean_key)
        
        # 3. Handle nested dictionaries recursively
        if isinstance(value, dict):
            new_dict[clean_key] = sanitize_keys(value)
        elif isinstance(value, list):
            new_dict[clean_key] = [
                sanitize_keys(x) if isinstance(x, dict) else x 
                for x in value
            ]
        else:
            new_dict[clean_key] = value
            
    return new_dict