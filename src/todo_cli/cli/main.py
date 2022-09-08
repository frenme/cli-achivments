#!/usr/bin/env python3
"""
TODO CLI - Local Task Manager

A command-line task management application with SQLite backend.
Supports task creation, editing, filtering, and JSON export/import.
"""
import argparse
import sys
from ..core.task_service import TaskService
from ..utils.export import TaskExporter
from ..utils.simple_table import tabulate
from ..config import config
from ..utils.validators import validate_task_title, validate_task_description, validate_tags, validate_priority
from ..utils.utils import format_date, truncate_text, get_completion_percentage
from ..version import __version__

def add_task(args):
    valid, msg = validate_task_title(args.title)
    if not valid:
        print(f"Error: {msg}")
        return
    
    description = args.description or ""
    valid, msg = validate_task_description(description)
    if not valid:
        print(f"Error: {msg}")
        return
    
    tags = args.tags or ""
    valid, msg = validate_tags(tags)
    if not valid:
        print(f"Error: {msg}")
        return
    
    priority = getattr(args, 'priority', config.default_priority)
    valid, msg = validate_priority(priority)
    if not valid:
        print(f"Error: {msg}")
        return
    
    service = TaskService(config.db_path)
    task_id = service.add_task(args.title, description, tags, priority)
    print(f"Task added with ID: {task_id}")

def list_tasks(args):
    service = TaskService(config.db_path)
    status_filter = getattr(args, 'status', None)
    tag_filter = getattr(args, 'tag', None)
    date_filter = getattr(args, 'date', None)
    priority_filter = getattr(args, 'priority', None)
    search_term = getattr(args, 'search', None)
    tasks = service.get_all_tasks(status_filter, tag_filter, date_filter, priority_filter, search_term)
    
    if not tasks:
        print("No tasks found.")
        return
    
    table_data = []
    for task in tasks:
        status_icon = config.status_icons.get(task.status, "○")
        description = truncate_text(task.description, 50)
        tags = task.tags or ""
        
        priority_icon = config.priority_icons.get(task.priority, "🟡")
        
        table_data.append([
            task.id,
            status_icon,
            priority_icon,
            task.title,
            description,
            tags,
            format_date(task.created_at)
        ])
    
    headers = ["ID", "Status", "Priority", "Title", "Description", "Tags", "Created"]
    print(tabulate(table_data, headers=headers, tablefmt=config.table_format))

def delete_task(args):
    service = TaskService(config.db_path)
    if service.delete_task(args.id):
        print(f"Task {args.id} deleted.")
    else:
        print(f"Task {args.id} not found.")

def complete_task(args):
    service = TaskService(config.db_path)
    if service.update_task_status(args.id, "completed"):
        print(f"Task {args.id} marked as completed.")
    else:
        print(f"Task {args.id} not found.")

def reopen_task(args):
    service = TaskService(config.db_path)
    if service.update_task_status(args.id, "pending"):
        print(f"Task {args.id} reopened.")
    else:
        print(f"Task {args.id} not found.")

def export_tasks(args):
    exporter = TaskExporter(config.db_path)
    filename = args.output or "tasks.json"
    count = exporter.export_to_json(filename)
    print(f"Exported {count} tasks to {filename}")

def import_tasks(args):
    exporter = TaskExporter(config.db_path)
    filename = args.input or "tasks.json"
    count = exporter.import_from_json(filename)
    
    if count is None:
        print(f"Error: Could not read file {filename}")
    else:
        print(f"Imported {count} tasks from {filename}")

def edit_task(args):
    service = TaskService(config.db_path)
    
    title = args.title if hasattr(args, 'title') and args.title else None
    description = args.description if hasattr(args, 'description') and args.description else None
    tags = args.tags if hasattr(args, 'tags') and args.tags else None
    priority = args.priority if hasattr(args, 'priority') and args.priority else None
    
    if service.update_task(args.id, title, description, tags, priority):
        print(f"Task {args.id} updated.")
    else:
        print(f"Task {args.id} not found or no changes made.")

def show_task(args):
    service = TaskService(config.db_path)
    task = service.get_task_by_id(args.id)
    
    if not task:
        print(f"Task {args.id} not found.")
        return
    
    print(f"Task ID: {task.id}")
    print(f"Title: {task.title}")
    print(f"Description: {task.description}")
    print(f"Status: {task.status}")
    print(f"Priority: {task.priority}")
    print(f"Tags: {task.tags}")
    print(f"Created: {task.created_at}")
    print(f"Updated: {task.updated_at}")

def show_stats(args):
    service = TaskService(config.db_path)
    stats = service.get_task_stats()
    
    print("Task Statistics:")
    print(f"Total tasks: {stats['total']}")
    print(f"Pending: {stats['pending']}")
    print(f"Completed: {stats['completed']}")
    print(f"High priority pending: {stats['high_priority']}")
    
    if stats['total'] > 0:
        completion_rate = get_completion_percentage(stats['completed'], stats['total'])
        print(f"Completion rate: {completion_rate:.1f}%")

def clear_completed(args):
    service = TaskService(config.db_path)
    count = service.clear_completed_tasks()
    print(f"Deleted {count} completed tasks.")

def show_version(args):
    print(f"TODO CLI version {__version__}")

def show_help():
    print(f"TODO CLI - Local Task Manager v{__version__}")
    print("\nAvailable commands:")
    print("  add      - Add a new task")
    print("  list     - List tasks with optional filters")
    print("  show     - Show detailed task information")
    print("  edit     - Edit an existing task")
    print("  complete - Mark task as completed")
    print("  reopen   - Reopen a completed task")
    print("  delete   - Delete a task")
    print("  stats    - Show task statistics")
    print("  export   - Export tasks to JSON")
    print("  import   - Import tasks from JSON")
    print("  clear    - Clear all completed tasks")
    print("  version  - Show version information")
    print("\nFor detailed help on any command, use: python todo_cli.py <command> --help")

def main():
    parser = argparse.ArgumentParser(description='Local TODO manager')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    add_parser = subparsers.add_parser('add', help='Add new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('-d', '--description', help='Task description')
    add_parser.add_argument('-t', '--tags', help='Task tags')
    add_parser.add_argument('-p', '--priority', choices=['low', 'medium', 'high'], default='medium', help='Task priority')
    add_parser.set_defaults(func=add_task)
    
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('-s', '--status', choices=['pending', 'completed'], help='Filter by status')
    list_parser.add_argument('--tag', help='Filter by tag')
    list_parser.add_argument('-d', '--date', choices=['today', 'week'], help='Filter by date')
    list_parser.add_argument('--priority', choices=['low', 'medium', 'high'], help='Filter by priority')
    list_parser.add_argument('--search', help='Search in title and description')
    list_parser.set_defaults(func=list_tasks)
    
    delete_parser = subparsers.add_parser('delete', help='Delete task')
    delete_parser.add_argument('id', type=int, help='Task ID')
    delete_parser.set_defaults(func=delete_task)
    
    complete_parser = subparsers.add_parser('complete', help='Mark task as completed')
    complete_parser.add_argument('id', type=int, help='Task ID')
    complete_parser.set_defaults(func=complete_task)
    
    reopen_parser = subparsers.add_parser('reopen', help='Reopen completed task')
    reopen_parser.add_argument('id', type=int, help='Task ID')
    reopen_parser.set_defaults(func=reopen_task)
    
    export_parser = subparsers.add_parser('export', help='Export tasks to JSON')
    export_parser.add_argument('-o', '--output', help='Output filename (default: tasks.json)')
    export_parser.set_defaults(func=export_tasks)
    
    import_parser = subparsers.add_parser('import', help='Import tasks from JSON')
    import_parser.add_argument('-i', '--input', help='Input filename (default: tasks.json)')
    import_parser.set_defaults(func=import_tasks)
    
    edit_parser = subparsers.add_parser('edit', help='Edit task')
    edit_parser.add_argument('id', type=int, help='Task ID')
    edit_parser.add_argument('--title', help='New task title')
    edit_parser.add_argument('--description', help='New task description')
    edit_parser.add_argument('--tags', help='New task tags')
    edit_parser.add_argument('--priority', choices=['low', 'medium', 'high'], help='New task priority')
    edit_parser.set_defaults(func=edit_task)
    
    show_parser = subparsers.add_parser('show', help='Show task details')
    show_parser.add_argument('id', type=int, help='Task ID')
    show_parser.set_defaults(func=show_task)
    
    stats_parser = subparsers.add_parser('stats', help='Show task statistics')
    stats_parser.set_defaults(func=show_stats)
    
    clear_parser = subparsers.add_parser('clear', help='Clear all completed tasks')
    clear_parser.set_defaults(func=clear_completed)
    
    version_parser = subparsers.add_parser('version', help='Show version information')
    version_parser.set_defaults(func=show_version)
    
    args = parser.parse_args()
    
    try:
        if hasattr(args, 'func'):
            args.func(args)
        else:
            show_help()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()