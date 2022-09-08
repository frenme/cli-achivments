#!/usr/bin/env python3
"""
TODO CLI Application Entry Point
"""
import sys
import os

# Добавляем путь к src в PYTHONPATH
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_cli.cli.main import main

if __name__ == "__main__":
    main()