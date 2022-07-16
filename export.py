import json
from task_service import TaskService

class TaskExporter:
    def __init__(self, db_path="tasks.db"):
        self.service = TaskService(db_path)
    
    def export_to_json(self, filename="tasks.json"):
        tasks = self.service.get_all_tasks()
        tasks_data = [task.to_dict() for task in tasks]
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(tasks_data, f, ensure_ascii=False, indent=2)
        
        return len(tasks_data)