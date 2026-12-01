# Student Task Manager

A simple desktop app built with Python and Tkinter to help students organise assignments and study tasks.

## Features
- Add tasks using the input box or Enter key.
- Mark a task complete or incomplete.
- Delete a selected task.
- Clear all completed tasks.
- Automatically saves tasks in `tasks.json`.

## Requirements
- Python 3.9 or newer
- Tkinter (usually included with standard Python on Windows)

## Run
```bash
python main.py
```

## Prototype / user flow
1. Type a task such as `Revise Python loops`.
2. Select **Add task**.
3. Select the task and click **Mark complete** when finished.
4. Close and reopen the app; tasks remain saved.

## Project structure
- `main.py` — application and interface
- `tasks.json` — created automatically to store tasks

## Concepts demonstrated
Variables, lists, dictionaries, functions, JSON file handling, event-driven GUI programming.

## Future improvements
Add due dates, priorities, search, and task reminders.
