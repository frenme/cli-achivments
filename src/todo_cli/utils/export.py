import json
from ..core.task_service import TaskService

class TaskExporter:
    def __init__(self, db_path="tasks.db"):
        self.service = TaskService(db_path)
    
    def export_to_json(self, filename="tasks.json"):
        tasks = self.service.get_all_tasks()
        tasks_data = [task.to_dict() for task in tasks]
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(tasks_data, f, ensure_ascii=False, indent=2)
        
        return len(tasks_data)
    
    def import_from_json(self, filename="tasks.json"):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                tasks_data = json.load(f)
            
            imported_count = 0
            for task_data in tasks_data:
                title = task_data.get('title', '')
                description = task_data.get('description', '')
                tags = task_data.get('tags', '')
                priority = task_data.get('priority', 'medium')
                
                if title:
                    self.service.add_task(title, description, tags, priority)
                    imported_count += 1
            
            return imported_count
        except FileNotFoundError:
            return None
        except json.JSONDecodeError:
            return None