# context-engineering
demonstrates context engineering principles for AI agents and multi-agent systems

Issues
-----
Running from project root folder

$ uv run chap1/s1/main.py
Traceback (most recent call last):
  File "/Users/adiyen/poc/educative/python/context-engineering/chap1/s1/main.py", line 2, in <module>
    from common.engine_config import MODEL, SYSTEM_PROMPT, SEARCH_TOOL
ModuleNotFoundError: No module named 'common'

When you run uv run chap1/s1/main.py, python adds chap1/s1/ to 
sys.path, so "import common" can't find the common/ folder at the top level.

Quickest fix: from the project root, run it as a module:
$ uv run python -m chap1.s1.main

The -m flag puts the current directory (the project root) on sys.path, 
so common can be imported.

You can drop "python" from the command to make it shorter
$ uv run -m chap1.s1.main
Note: while using -m option, you have to drop ".py" suffix for the file

$ touch common/__init__.py
$ touch chap1/s1/__init__.py
$ touch chap1/s2/__init__.py
$ touch chap1/s2/main.py
$ uv run -m chap1.s2.main 





