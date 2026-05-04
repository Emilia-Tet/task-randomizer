# Home Task Randomizer

A Python tool that randomly selects tasks so you don't have to decide what to do next.
Works for household chores, errands, or any recurring task list you want to rotate fairly.

Supports weighted tasks – things that need more frequent attention get picked more often. 
Once all tasks are done, the cycle resets automatically.

## How it works
- Tasks are drawn randomly based on their weight
- Each draw decrements the weight until the task is fully done for this cycle
- When all tasks are complete, done tasks swap back to the queue

## Setup
1. Copy `task_input.example.json` to `task_input.json`
2. Adjust rooms and tasks to your needs
3. Run: `python main.py`