"""Route synthetic text requests through a supplied handler adapter."""

import re


# Rule order is the priority when more than one keyword is present.
RULES = (("help", "support"), ("calculate", "calculator"))


def route_request(request, call_handler):
    """Return a decision record and the adapter's response to the original request."""
    if not isinstance(request, str):
        raise TypeError("request must be text")

    words = set(re.findall(r"\b\w+\b", request.lower()))
    matches = [(rule, handler) for rule, handler in RULES if rule in words]
    chosen_rule, handler = matches[0] if matches else ("no_match", "fallback")
    decision = {
        "matched_rules": tuple(rule for rule, _ in matches),
        "chosen_rule": chosen_rule,
        "handler": handler,
    }
    return decision, call_handler(handler, request)


def local_handler(handler, request):
    """Stand in for the callable that would invoke the selected service."""
    return {
        "support": "Mock support response",
        "calculator": "Mock calculator response",
        "fallback": "Mock fallback response",
    }[handler]


if __name__ == "__main__":
    for request in ("help", "calculate", "unknown", "calculate and help"):
        decision, response = route_request(request, local_handler)
        print(
            f"{request!r} -> {decision['handler']} "
            f"(rule={decision['chosen_rule']}, matched={decision['matched_rules']})"
        )
        print(f"  {response}")
