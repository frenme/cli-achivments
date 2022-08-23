def validate_task_title(title):
    if not title or not title.strip():
        return False, "Task title cannot be empty"
    
    if len(title) > 200:
        return False, "Task title is too long (max 200 characters)"
    
    return True, ""

def validate_task_description(description):
    if len(description) > 1000:
        return False, "Task description is too long (max 1000 characters)"
    
    return True, ""

def validate_tags(tags):
    if tags and len(tags) > 500:
        return False, "Tags are too long (max 500 characters)"
    
    return True, ""

def validate_priority(priority):
    valid_priorities = ['low', 'medium', 'high']
    if priority not in valid_priorities:
        return False, f"Priority must be one of: {', '.join(valid_priorities)}"
    
    return True, ""