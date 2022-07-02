from datetime import datetime
from database import TaskDatabase

class Task:
    def __init__(self, title, description="", tags="", task_id=None, 
                 status="pending", created_at=None, updated_at=None):
        self.id = task_id
        self.title = title
        self.description = description
        self.status = status
        self.tags = tags
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'tags': self.tags,
            'created_at': str(self.created_at),
            'updated_at': str(self.updated_at)
        }
    
    @staticmethod
    def from_row(row):
        return Task(
            task_id=row[0],
            title=row[1],
            description=row[2],
            status=row[3],
            tags=row[4],
            created_at=row[5],
            updated_at=row[6]
        )