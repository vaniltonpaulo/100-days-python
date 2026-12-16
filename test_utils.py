import inspect
import io
import tokenize


def _split_example(line):
    """Split one example into (call, expected), or return None if it isn't one.

    Understands both styles exercises use:
        f(1) ➞ 2
        f(1) # 2
    """
    if not line or line.startswith("#"):
        return None
    if "➞" in line:
        call, _, expected = line.partition("➞")
        return call.strip(), expected.strip()
    # Use Python's own tokenizer to find the comment, so a "#" inside a
    # string such as f("#abc") isn't mistaken for the start of the result.
    try:
        for token in tokenize.generate_tokens(io.StringIO(line).readline):
            if token.type == tokenize.COMMENT:
                col = token.start[1]
                return line[:col].strip(), line[col + 1:].strip()
    except (tokenize.TokenError, SyntaxError):
        pass
    return None


class Test:
    _passed = 0
    _failed = 0

    @classmethod
    def assert_equals(cls, actual, expected, msg=None):
        if actual == expected:
            cls._passed += 1
            print(f"  PASS")
        else:
            cls._failed += 1
            label = f" ({msg})" if msg else ""
            print(f"  FAIL{label}: expected {repr(expected)}, got {repr(actual)}")

    @classmethod
    def run(cls, examples):
        """Run tests pasted straight from the exercise, e.g.

            Test.run('''
            findLargestNum([4, 5, 1, 3]) ➞ 5
            findLargestNum([300, 200, 600, 150]) ➞ 600
            ''')
        """
        caller_globals = inspect.stack()[1].frame.f_globals
        # Some exercises write JavaScript-style values; treat them as Python ones.
        namespace = {"true": True, "false": False, "null": None, **caller_globals}

        found = 0
        for line in examples.strip().splitlines():
            parts = _split_example(line.strip())
            if parts is None:
                continue  # blank lines, notes and comments
            call, expected = parts
            found += 1
            try:
                actual = eval(call, namespace)
                expected_value = eval(expected, namespace)
            except Exception as e:
                cls._failed += 1
                print(f"  ERROR ({call}): {type(e).__name__}: {e}")
                continue
            cls.assert_equals(actual, expected_value, msg=call)

        if found == 0:
            print("  WARNING: no examples found. Write them as  f(x) ➞ result  or  f(x) # result")
        cls._print_summary(caller_globals)

    @classmethod
    def summary(cls):
        cls._print_summary(inspect.stack()[1].frame.f_globals)

    @classmethod
    def _print_summary(cls, caller_globals):
        functions = [
            name for name, obj in caller_globals.items()
            if inspect.isfunction(obj) and obj.__module__ == caller_globals.get("__name__")
        ]

        total = cls._passed + cls._failed
        print(f"{cls._passed}/{total} tests passed", end="")
        if cls._failed:
            print(f" | {cls._failed} failed")
        else:
            print(" ✓")
        print(f"Hi Paulo, you have completed {len(functions)} functions so far")
        cls._passed = 0
        cls._failed = 0
