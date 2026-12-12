"""Validate a synthetic dependency plan and produce a topological order."""


def validate_dependencies(plan):
    """Raise ValueError if a named dependency is absent from the plan."""
    for task, dependencies in plan.items():
        for dependency in dependencies:
            if dependency not in plan:
                raise ValueError(f"Task {task} depends on unknown task {dependency}")


def order_tasks(plan):
    """Return task IDs in dependency order or raise ValueError."""
    validate_dependencies(plan)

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


if __name__ == "__main__":
    plan = {"C": ["B"], "A": [], "B": ["A"]}
    print(f"Task order: {order_tasks(plan)}")
