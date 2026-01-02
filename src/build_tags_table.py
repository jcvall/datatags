def build_tags_table(data_list, headers=None):
    """
    Transforms a list of dicts into a structure ready for dynamic document tables.
    
    Input: [{'name': 'John', 'age': 30}, {'name': 'Jane', 'age': 25}]
    Output: {
        'headers': ['Name', 'Age'],
        'rows': [
            {'cells': ['John', 30]},
            {'cells': ['Jane', 25]}
        ]
    }
    """
    if not data_list:
        return {'headers': [], 'rows': []}

    # 1. Infer headers if not provided
    if not headers:
        keys = data_list[0].keys()
        headers = [k.replace('_', ' ').title() for k in keys]
        keys_map = list(keys)
    else:
        # Assumes headers match keys roughly or strictly
        keys_map = list(data_list[0].keys())

    rows = []
    for item in data_list:
        # Create an ordered list of values matching the headers
        row_values = [item.get(k, "") for k in keys_map]
        rows.append({'cells': row_values})

    return {
        'headers': headers,
        'rows': rows
    }