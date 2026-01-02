from docxtpl import DocxTemplate

def validate_tags(template_path, context_dict):
    """
    Checks your Python dictionary against the Word template
    and warns you about missing keys.
    """
    doc = DocxTemplate(template_path)
    
    # 1. Get all variable names declared in the {{ }} tags of the doc
    needed_keys = doc.get_undeclared_template_variables()
    
    provided_keys = set(context_dict.keys())
    
    missing = needed_keys - provided_keys
    unused = provided_keys - needed_keys
    
    print(f"--- Template Validation for {template_path} ---")
    if missing:
        print(f"[!] MISSING KEYS (Doc needs these, but you didn't provide them):")
        print(f"    {', '.join(missing)}")
    else:
        print("[+] All template keys are covered.")
        
    if unused:
        print(f"[i] UNUSED KEYS (You sent these, but the Doc doesn't use them):")
        print(f"    {', '.join(list(unused)[:5])} ... ({len(unused)} total)")