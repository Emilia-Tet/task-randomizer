import json
import os
from random import choice

input_file = 'task_input.json'
output_file = 'task_done.json'


def read_file(filename):
    if not os.path.exists(filename):
        return {}
    with open(filename, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def save_to_file(filename, data):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def is_input_empty(data):
    """Check if all task lists are empty."""
    return all(len(v) == 0 for v in data.values()) and bool(data)


def reset_cycle():
    """Swap done back to input and clear done."""
    tasks_done = read_file(output_file)
    save_to_file(input_file, tasks_done)
    save_to_file(output_file, {})
    print("All tasks done! Starting a new cycle.")


def transfer_task(task_list, tasks_done, chosen_key, chosen_element):
    """Decrement weight in input, increment in done. Remove from input if weight hits 0."""
    chosen_element["weight"] -= 1

    if chosen_key not in tasks_done:
        tasks_done[chosen_key] = []

    existing = next(
        (t for t in tasks_done[chosen_key] if t["task"] == chosen_element["task"]),
        None
    )
    if existing:
        existing["weight"] += 1
    else:
        tasks_done[chosen_key].append({"task": chosen_element["task"], "weight": 1})

    if chosen_element["weight"] == 0:
        task_list[chosen_key].remove(chosen_element)


def main():
    task_list = read_file(input_file)
    tasks_done = read_file(output_file)

    if not task_list or is_input_empty(task_list):
        reset_cycle()
        task_list = read_file(input_file)
        tasks_done = {}

    available_keys = [k for k, v in task_list.items() if v]
    if not available_keys:
        print("No tasks available.")
        return

    chosen_key = choice(available_keys)
    chosen_element = choice(task_list[chosen_key])

    print(f"Now it's time for {chosen_key}: {chosen_element['task']}")

    transfer_task(task_list, tasks_done, chosen_key, chosen_element)

    save_to_file(input_file, task_list)
    save_to_file(output_file, tasks_done)


if __name__ == '__main__':
    main()