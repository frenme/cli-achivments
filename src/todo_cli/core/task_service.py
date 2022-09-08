from .database import TaskDatabase
from .models import Task
import sqlite3
from datetime import datetime, timedelta

class TaskService:
    def __init__(self, db_path="tasks.db"):
        self.db = TaskDatabase(db_path)
    
    def add_task(self, title, description="", tags="", priority="medium"):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO tasks (title, description, tags, priority)
            VALUES (?, ?, ?, ?)
        ''', (title, description, tags, priority))
        task_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return task_id
    
    def get_all_tasks(self, status_filter=None, tag_filter=None, date_filter=None, priority_filter=None, search_term=None):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        where_clauses = []
        params = []
        
        if status_filter:
            where_clauses.append('status = ?')
            params.append(status_filter)
        
        if tag_filter:
            where_clauses.append('tags LIKE ?')
            params.append(f'%{tag_filter}%')
        
        if priority_filter:
            where_clauses.append('priority = ?')
            params.append(priority_filter)
        
        if search_term:
            where_clauses.append('(title LIKE ? OR description LIKE ?)')
            params.extend([f'%{search_term}%', f'%{search_term}%'])
        
        if date_filter:
            if date_filter == 'today':
                today = datetime.now().date()
                where_clauses.append('DATE(created_at) = ?')
                params.append(str(today))
            elif date_filter == 'week':
                week_ago = (datetime.now() - timedelta(days=7)).date()
                where_clauses.append('DATE(created_at) >= ?')
                params.append(str(week_ago))
        
        priority_order = "CASE priority WHEN 'high' THEN 1 WHEN 'medium' THEN 2 WHEN 'low' THEN 3 ELSE 2 END"
        
        if where_clauses:
            query = f'SELECT * FROM tasks WHERE {" AND ".join(where_clauses)} ORDER BY {priority_order}, created_at DESC'
            cursor.execute(query, params)
        else:
            cursor.execute(f'SELECT * FROM tasks ORDER BY {priority_order}, created_at DESC')
        
        rows = cursor.fetchall()
        conn.close()
        return [Task.from_row(row) for row in rows]
    
    def delete_task(self, task_id):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        deleted = cursor.rowcount > 0
        conn.commit()
        conn.close()
        return deleted
    
    def update_task_status(self, task_id, status):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE tasks SET status = ?, updated_at = CURRENT_TIMESTAMP 
            WHERE id = ?
        ''', (status, task_id))
        updated = cursor.rowcount > 0
        conn.commit()
        conn.close()
        return updated
    
    def update_task(self, task_id, title=None, description=None, tags=None, priority=None):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        updates = []
        params = []
        
        if title is not None:
            updates.append('title = ?')
            params.append(title)
        
        if description is not None:
            updates.append('description = ?')
            params.append(description)
        
        if tags is not None:
            updates.append('tags = ?')
            params.append(tags)
        
        if priority is not None:
            updates.append('priority = ?')
            params.append(priority)
        
        if updates:
            updates.append('updated_at = CURRENT_TIMESTAMP')
            params.append(task_id)
            query = f'UPDATE tasks SET {", ".join(updates)} WHERE id = ?'
            cursor.execute(query, params)
            updated = cursor.rowcount > 0
        else:
            updated = False
        
        conn.commit()
        conn.close()
        return updated
    
    def get_task_by_id(self, task_id):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Task.from_row(row)
        return None
    
    def get_task_stats(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE status = "pending"')
        pending_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE status = "completed"')
        completed_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE priority = "high" AND status = "pending"')
        high_priority_count = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'pending': pending_count,
            'completed': completed_count,
            'high_priority': high_priority_count,
            'total': pending_count + completed_count
        }
    
    def clear_completed_tasks(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE status = "completed"')
        deleted_count = cursor.rowcount
        conn.commit()
        conn.close()
        return deleted_count