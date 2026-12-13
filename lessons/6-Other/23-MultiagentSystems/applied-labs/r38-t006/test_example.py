import unittest

from example import order_tasks


class TaskOrderTests(unittest.TestCase):
    def test_chain_is_ordered_by_dependencies(self):
        self.assertEqual(order_tasks({"C": ["B"], "A": [], "B": ["A"]}), ["A", "B", "C"])

    def test_shared_dependency_appears_once(self):
        plan = {"D": ["B", "C"], "C": ["A"], "B": ["A"], "A": []}
        self.assertEqual(order_tasks(plan), ["A", "B", "C", "D"])

    def test_empty_and_single_task(self):
        self.assertEqual(order_tasks({}), [])
        self.assertEqual(order_tasks({"A": []}), ["A"])

    def test_two_task_cycle_and_self_cycle(self):
        for plan in ({"A": ["B"], "B": ["A"]}, {"A": ["A"]}):
            with self.subTest(plan=plan):
                with self.assertRaisesRegex(ValueError, "Cycle detected at task A"):
                    order_tasks(plan)

    def test_unknown_dependency_names_both_tasks(self):
        with self.assertRaisesRegex(ValueError, "Task A depends on unknown task missing"):
            order_tasks({"A": ["missing"]})
