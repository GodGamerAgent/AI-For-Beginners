"""Snapshot before extracting dependency validation from order_tasks."""


def order_tasks(plan):
    """Return task IDs in dependency order or raise ValueError."""
    for task, dependencies in plan.items():
        for dependency in dependencies:
            if dependency not in plan:
                raise ValueError(f"Task {task} depends on unknown task {dependency}")

    active = set()
    finished = set()
    order = []

    def visit(task):
        if task in active:
            raise ValueError(f"Cycle detected at task {task}")
        if task in finished:
            return

        active.add(task)
        for dependency in plan[task]:
            visit(dependency)
        active.remove(task)
        finished.add(task)
        order.append(task)

    for task in plan:
        visit(task)
    return order
