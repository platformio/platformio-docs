---
description: "A command that runs the test program, such as a simulator, and prints its output for the test runner (platformio.ini option test_testing_command)."
---

# `test_testing_command`

- **Type:** String
- **Multiple values:** Yes

A custom testing command that executes test cases and returns results to the standard output.

Typically, a default value for the [Native](/hardware/platforms/native) is equal to:

```ini
[env:myenv]
platform = native
test_testing_command =
  ${platformio.build_dir}/${this.__env__}/program
```

You can override the default command and pass extra program arguments:

```ini
[env:myenv]
platform = native
test_testing_command =
  ${platformio.build_dir}/${this.__env__}/program
  arg1
  --option2
  option2_value
```

Note that you can pass extra arguments to the program using CLI and [`pio test --program-arg`](../../cli/pio-test.md#cmdoption-pio-test-a) option.

The command replaces the simulator that a development platform provides. On an
embedded platform without such a simulator, `pio test` still uploads the
firmware first: skip it with
[`--without-uploading`](../../cli/pio-test.md#cmdoption-pio-test-without-uploading).

See [Simulators](../../../unit-testing/simulators/index.md) examples.
