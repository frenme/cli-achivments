def tabulate(data, headers, tablefmt="grid"):
    if not data:
        return ""
    
    if tablefmt == "grid":
        return format_grid_table(data, headers)
    else:
        return format_simple_table(data, headers)

def format_simple_table(data, headers):
    if not data:
        return ""
    
    col_widths = []
    for i, header in enumerate(headers):
        max_width = len(str(header))
        for row in data:
            if i < len(row):
                max_width = max(max_width, len(str(row[i])))
        col_widths.append(max_width)
    
    lines = []
    
    header_line = " | ".join(str(headers[i]).ljust(col_widths[i]) for i in range(len(headers)))
    lines.append(header_line)
    lines.append("-" * len(header_line))
    
    for row in data:
        row_line = " | ".join(str(row[i] if i < len(row) else "").ljust(col_widths[i]) for i in range(len(headers)))
        lines.append(row_line)
    
    return "\n".join(lines)

def format_grid_table(data, headers):
    if not data:
        return ""
    
    col_widths = []
    for i, header in enumerate(headers):
        max_width = len(str(header))
        for row in data:
            if i < len(row):
                max_width = max(max_width, len(str(row[i])))
        col_widths.append(max_width + 2)
    
    lines = []
    
    top_border = "+" + "+".join("-" * width for width in col_widths) + "+"
    lines.append(top_border)
    
    header_line = "|" + "|".join(f" {str(headers[i]).ljust(col_widths[i]-2)} " for i in range(len(headers))) + "|"
    lines.append(header_line)
    lines.append(top_border)
    
    for row in data:
        row_line = "|" + "|".join(f" {str(row[i] if i < len(row) else '').ljust(col_widths[i]-2)} " for i in range(len(headers))) + "|"
        lines.append(row_line)
    
    lines.append(top_border)
    
    return "\n".join(lines)