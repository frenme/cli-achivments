from datetime import datetime

def format_date(date_str):
    if isinstance(date_str, str):
        try:
            dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            return dt.strftime('%Y-%m-%d %H:%M')
        except:
            return str(date_str)[:19]
    return str(date_str)[:19]

def truncate_text(text, max_length=50):
    if not text:
        return ""
    
    if len(text) <= max_length:
        return text
    
    return text[:max_length - 3] + "..."

def get_completion_percentage(completed, total):
    if total == 0:
        return 0.0
    return (completed / total) * 100