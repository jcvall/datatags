class DataSet:
    def __init__(self, data):
        self._data = data  # Expects a list of dicts

    def retain(self, func):
        """Filters data based on a lambda function."""
        self._data = [row for row in self._data if func(row)]
        return self  # Return self for chaining

    def segment(self, by):
        """Organizes data into a dictionary of lists (Group By)."""
        grouped = defaultdict(list)
        for row in self._data:
            key = row.get(by, "Unknown")
            grouped[key].append(row)
        
        # We return a 'GroupedSet' to handle the next step (aggregation)
        return GroupedSet(grouped)

class GroupedSet:
    def __init__(self, grouped_data):
        self._groups = grouped_data

    def compute(self, metrics):
        """
        Aggregates data. 
        metrics = {'output_name': ('key_to_measure', 'operation')}
        operations: 'sum', 'mean', 'count', 'max', 'min'
        """
        results = {}
        for group_key, rows in self._groups.items():
            group_summary = {}
            for name, (key, op) in metrics.items():
                values = [r.get(key) for r in rows if r.get(key) is not None]
                
                if op == 'count': val = len(rows)
                elif not values: val = 0 # Handle empty
                elif op == 'sum': val = sum(values)
                elif op == 'mean': val = statistics.mean(values)
                elif op == 'max': val = max(values)
                elif op == 'min': val = min(values)
                else: val = None
                
                group_summary[name] = val
            results[group_key] = group_summary
        return results


    def pivot(self, index, columns, values, op='sum'):
        """
        Creates a cross-tabulation (Pivot Table).
        index: The key to use for rows (outer dictionary keys).
        columns: The key to use for columns (inner dictionary keys).
        values: The key containing the numbers to aggregate.
        op: The operation ('sum', 'mean', 'count', 'max', 'min').
        """
        # Step 1: Bucket the values
        # Structure: temp[row_key][col_key] = [list of values]
        temp = defaultdict(lambda: defaultdict(list))
        
        for row in self._data:
            r_key = row.get(index, "Unknown")
            c_key = row.get(columns, "Unknown")
            val = row.get(values)
            
            if val is not None:
                temp[r_key][c_key].append(val)

        # Step 2: Perform the Aggregation
        results = {}
        for r_key, cols in temp.items():
            results[r_key] = {}
            for c_key, val_list in cols.items():
                if not val_list: 
                    final = 0
                elif op == 'sum':   final = sum(val_list)
                elif op == 'count': final = len(val_list)
                elif op == 'mean':  final = statistics.mean(val_list)
                elif op == 'max':   final = max(val_list)
                elif op == 'min':   final = min(val_list)
                else: final = None
                
                results[r_key][c_key] = final
                
        return results
