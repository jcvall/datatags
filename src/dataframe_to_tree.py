import pandas as pd
import numpy as np

def dataframe_to_tree(df, hierarchy, value_col=None, agg_func=None):
    """
    Converts a flat DataFrame into a nested dictionary (Tree) based on a hierarchy.
    
    Args:
        df (pd.DataFrame): The source dataframe.
        hierarchy (list): List of column names to create the tree depth (e.g. ['Region', 'Dept']).
        value_col (str, optional): The column to use for the leaf value. If None, returns the full record.
        agg_func (str, optional): If provided ('sum', 'mean', 'count'), aggregates the value_col at the leaf.
                                  If None, leaf is a list of values/records.

    Returns:
        dict: Nested dictionary using native Python types (int, float, str).
    """
    
    # 1. Helper to safely convert NumPy types to Python Native types
    #    (Crucial for Jinja2 and JSON serialization)
    def safe_type(val):
        if isinstance(val, (np.integer, np.int64)):
            return int(val)
        elif isinstance(val, (np.floating, np.float64)):
            return float(val)
        elif pd.isna(val):
            return None
        return val

    # 2. Build the Tree
    tree = {}
    
    # We convert to dict records first to iterate efficiently
    # This is often cleaner than recursing through groupby objects for custom trees
    records = df.to_dict(orient='records')

    for row in records:
        current_level = tree
        
        # A. Traverse the hierarchy (create branches)
        for depth, col_name in enumerate(hierarchy):
            key = safe_type(row[col_name])
            
            # If we are at the last step of the hierarchy, we place the value
            if depth == len(hierarchy) - 1:
                # Decide what the leaf value is
                if value_col:
                    leaf_val = safe_type(row[value_col])
                else:
                    # Exclude hierarchy keys from the leaf record to save space
                    leaf_val = {k: safe_type(v) for k, v in row.items() if k not in hierarchy}

                # Initialize list if key doesn't exist
                if key not in current_level:
                    current_level[key] = []
                
                current_level[key].append(leaf_val)
            
            else:
                # Dive deeper
                if key not in current_level:
                    current_level[key] = {}
                current_level = current_level[key]

    # 3. Optional: Post-Processing Aggregation (Collapse Lists into Single Numbers)
    if agg_func and value_col:
        def recursive_agg(node):
            for k, v in node.items():
                if isinstance(v, list):
                    # We found a leaf list, aggregate it
                    values = [x for x in v if x is not None]
                    if not values:
                        node[k] = 0 if agg_func in ['sum','median' ,'count'] else None
                    elif agg_func == 'sum':
                        node[k] = sum(values)
                    elif agg_func == 'median':
                        node[k] = median(values)
                    elif agg_func == 'count':
                        node[k] = len(values)
                    elif agg_func == 'mean':
                        node[k] = sum(values) / len(values)
                elif isinstance(v, dict):
                    # Keep diving
                    recursive_agg(v)
        
        recursive_agg(tree)

    return tree