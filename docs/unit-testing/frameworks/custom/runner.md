---
description: "See more custom test runner Examples."
---

# Custom Test Runner

Setting the [test_framework](../../../reference/platformio-ini/env/test-framework.md) option to the `custom` will instruct PlatformIO to look for a `test_custom_runner.py` file located in the current (running) test folder. If the file is not found, PlatformIO will check the parent folders in a tree until reaches the [test_dir](../../../reference/platformio-ini/platformio/test-dir.md).

If you plan to use a custom test framework for ALL tests, put the `test_custom_runner.py` file at the root of [test_dir](../../../reference/platformio-ini/platformio/test-dir.md). Otherwise, use [Test Hierarchy](../../structure/hierarchy.md) and put it to the test folder or to the group of tests that depend on it.

The `test_custom_runner.py` is a Python-based script. It must contain the [CustomTestRunner](./api.md#unit-testing-frameworks-custom-api-test-runner) class. See a base example of `test_custom_runner.py`:

```python
from platformio.public import TestRunnerBase

class CustomTestRunner(TestRunnerBase):
    pass
```

In case you want to override the functionality of the existing testing framework, you have to inherit its class. For example, let's override a "testing" stage for the [Unity](../unity.md):

```python
from platformio.public import TestCase, TestCaseSource, TestStatus, UnityTestRunner


class CustomTestRunner(UnityTestRunner):
    def stage_testing(self):
        # 1. Gather test results from Serial, HTTP, Socket, or other sources
        # 2. Report test results (add cases)

        # Example: Report succeed result with duration (optional)
        self.test_suite.add_case(
            TestCase(name="test_connectivity", status=TestStatus.PASSED, duration=1.34)
        )

        # Example: Report failed result with source file
        self.test_suite.add_case(
            TestCase(
                name="test_calculator_division",
                status=TestStatus.FAILED,
                message="Expected 32 Was 33",
                stdout="test/test_desktop/test_calculator.cpp:43:test_calculator_division:FAIL: Expected 32 Was 33",
                duration=0.44,
                source=TestCaseSource(
                    filename="test/test_desktop/test_calculator.cpp", line=43
                ),
            )
        )
```

## Report the end of testing {#on-finish}

If your runner parses the output of the test program, call
`self.test_suite.on_finish()` when the last line of the results arrives. This
example is for a test program that prints lines such as `PASS test_addition`,
and `DONE` at the end:

```python
from platformio.public import TestCase, TestRunnerBase, TestStatus


class CustomTestRunner(TestRunnerBase):
    def on_testing_line_output(self, line):
        super().on_testing_line_output(line)
        status, _, name = line.strip().partition(" ")
        if status in ("PASS", "FAIL"):
            self.test_suite.add_case(
                TestCase(
                    name=name,
                    status=TestStatus.PASSED if status == "PASS" else TestStatus.FAILED,
                )
            )
        elif status == "DONE":
            self.test_suite.on_finish()
```

Without this call, PlatformIO does not know that the tests are done:

| Where the tests run | Result |
| --- | --- |
| On a board | An error after [`test_timeout`](../../../reference/platformio-ini/env/test-timeout.md) seconds without output |
| In a simulator of the development platform | An error when the simulator exits, or after `test_timeout` |
| A native program or `test_testing_command` | A warning when the program exits |

The runners for Unity, GoogleTest and Doctest make the call themselves. A runner
that inherits one of them needs it only if it replaces
`on_testing_line_output`. A runner with its own `stage_testing` does not need
it: testing ends when the method returns.

See more custom test runner [Examples](./examples/index.md).
