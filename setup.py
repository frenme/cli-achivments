#!/usr/bin/env python3
from setuptools import setup, find_packages
import os
import sys

# Добавляем src в путь для импорта version
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_cli.version import __version__, __author__, __description__

setup(
    name='todo-cli',
    version=__version__,
    author=__author__,
    description=__description__,
    long_description=open('README.md', 'r', encoding='utf-8').read() if os.path.exists('README.md') else __description__,
    long_description_content_type='text/markdown',
    package_dir={'': 'src'},
    packages=find_packages(where='src'),
    python_requires='>=3.10',
    entry_points={
        'console_scripts': [
            'todo=todo_cli.cli.main:main',
        ],
    },
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Office/Business :: Scheduling',
        'Topic :: Utilities',
    ],
)