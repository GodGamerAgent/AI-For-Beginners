import unittest

from example import local_handler, route_request


class RouterTests(unittest.TestCase):
    def test_single_intents_and_fallback(self):
        for request, chosen, matches, handler, response in [
            ("help", "help", ("help",), "support", "Mock support response"),
            ("calculate", "calculate", ("calculate",), "calculator", "Mock calculator response"),
            ("unknown", "no_match", (), "fallback", "Mock fallback response"),
        ]:
            with self.subTest(request=request):
                self.assertEqual(
                    route_request(request, local_handler),
                    ({"matched_rules": matches, "chosen_rule": chosen, "handler": handler},
                     response),
                )

    def test_ambiguity_follows_rule_priority_and_passes_original_text(self):
        calls = []

        def record_call(handler, request):
            calls.append((handler, request))
            return "adapter result"

        request = "Calculate, then HELP!"
        decision, response = route_request(request, record_call)
        self.assertEqual(decision, {
            "matched_rules": ("help", "calculate"),
            "chosen_rule": "help",
            "handler": "support",
        })
        self.assertEqual(calls, [("support", request)])
        self.assertEqual(response, "adapter result")

    def test_only_whole_words_match(self):
        for request in ("", "helpful", "recalculate"):
            with self.subTest(request=request):
                decision, _ = route_request(request, local_handler)
                self.assertEqual(decision["chosen_rule"], "no_match")
                self.assertEqual(decision["handler"], "fallback")

    def test_non_text_request_raises(self):
        with self.assertRaisesRegex(TypeError, "request must be text"):
            route_request(None, local_handler)

    def test_adapter_error_propagates_without_retrying_or_using_fallback(self):
        calls = []

        def broken_adapter(handler, request):
            calls.append(handler)
            raise RuntimeError("fixture adapter unavailable")

        with self.assertRaisesRegex(RuntimeError, "fixture adapter unavailable"):
            route_request("help", broken_adapter)
        self.assertEqual(calls, ["support"])
