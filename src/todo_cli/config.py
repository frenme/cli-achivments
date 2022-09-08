import os

class Config:
    def __init__(self):
        self.db_path = os.getenv('TODO_DB_PATH', 'tasks.db')
        self.default_priority = os.getenv('TODO_DEFAULT_PRIORITY', 'medium')
        self.table_format = os.getenv('TODO_TABLE_FORMAT', 'grid')
        
        self.priority_icons = {
            'high': '🔴',
            'medium': '🟡', 
            'low': '🟢'
        }
        
        self.status_icons = {
            'completed': '✓',
            'pending': '○'
        }

config = Config()