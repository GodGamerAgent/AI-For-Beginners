# Route requests with an offline adapter

The lesson separates a higher-level interface from the work it delegates. This local lab applies that idea to request routing. A rule-based router decides which handler to call. A supplied callable, `call_handler(handler_name, original_request)`, stands in for the external handler service. The deterministic mock returns fixed strings. Service availability, authentication, latency, retry behavior, and real calculation or support responses require live integration checks.

From the repository root, run with Python 3 and its standard library.

~~~sh
python3 lessons/3-NeuralNetworks/05-Frameworks/applied-labs/r38-t005/example.py
~~~

The fixture sends `help`, `calculate`, `unknown`, and `calculate and help`.

~~~text
'help' -> support (rule=help, matched=('help',))
  Mock support response
'calculate' -> calculator (rule=calculate, matched=('calculate',))
  Mock calculator response
'unknown' -> fallback (rule=no_match, matched=())
  Mock fallback response
'calculate and help' -> support (rule=help, matched=('help', 'calculate'))
  Mock support response
~~~

The router compares whole, case-insensitive words. The `help` rule takes priority over `calculate`, even when `calculate` appears first in the request. The returned decision records the matching rules in priority order, the chosen rule, and the selected handler. Empty text or text with no matching keyword uses `no_match` and the fallback handler. An adapter error propagates to the caller. The fallback is reserved for unmatched intent.

Run the checks from the repository root.

~~~sh
python3 -m unittest discover -s lessons/3-NeuralNetworks/05-Frameworks/applied-labs/r38-t005 -p "test_*.py"
~~~
