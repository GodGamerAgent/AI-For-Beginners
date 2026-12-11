# Validate and order a task plan

The lesson's deliberative agents plan actions in advance. This lab uses a synthetic plan to show the planning step that checks prerequisites before anything runs. The plan is a dictionary from task IDs to lists of prerequisite IDs. It produces one serial order. It does not schedule or run agents, negotiate, or distribute work.

From the repository root, run with Python 3 and its standard library.

~~~sh
python3 lessons/6-Other/23-MultiagentSystems/applied-labs/r38-t006/example.py
~~~

The fixture is `{"C": ["B"], "A": [], "B": ["A"]}`. Even though `C` is listed first, it must wait for `B`, which in turn waits for `A`.

~~~text
Task order: ['A', 'B', 'C']
~~~

The baseline checked references inline at the start of `order_tasks`. The refactor extracts that responsibility into `validate_dependencies`. The traversal then visits each prerequisite before appending its task. Reaching a task already on the active visit path reveals a cycle. Reaching a completed task needs no further visit, so shared prerequisites appear once. When several tasks can run first, task and prerequisite declaration order make the result deterministic.

| Plan | Baseline and refactored result |
| --- | --- |
| `{"C": ["B"], "A": [], "B": ["A"]}` | `['A', 'B', 'C']` |
| `{}` | `[]` |
| `{"A": ["B"], "B": ["A"]}` | `ValueError: Cycle detected at task A` |
| `{"A": ["missing"]}` | `ValueError: Task A depends on unknown task missing` |

An unknown dependency is reported before traversal. A cycle means there is no valid ordering for the plan. The check log records before-and-after outputs and exit codes for the same fixtures.

Run the checks from the repository root.

~~~sh
python3 -m unittest discover -s lessons/6-Other/23-MultiagentSystems/applied-labs/r38-t006 -p "test_*.py"
~~~
