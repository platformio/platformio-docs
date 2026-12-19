---
description: Start the PlatformIO Home server from the command line.
---

# pio home

:::info

Changed in PlatformIO Core 6.3.0: PlatformIO Home is served at a session URL,
with a new random session ID on each start.

:::

Start the [PlatformIO Home](../../ide/platformio-home.md) web server
and open it in your browser.

## Usage {#usage}

```bash
pio home [OPTIONS]
```

## Options {#options}

### `--port` {#cmdoption-pio-home-port}

The HTTP port. Default: `8008`.

### `--host` {#cmdoption-pio-home-host}

The HTTP host. Default: `127.0.0.1`, which accepts connections only from this
computer. Use `0.0.0.0` to accept connections from other computers.

### `--no-open` {#cmdoption-pio-home-no-open}

Do not open PlatformIO Home in the browser.

### `--shutdown-timeout` {#cmdoption-pio-home-shutdown-timeout}

Stop the server after this many seconds without connected clients. Default:
`0`, which means never.

### `--session-id` {#cmdoption-pio-home-session-id}

The session ID: PlatformIO Home is served at `/session/<ID>/`, and the server
refuses other paths. It isolates this PlatformIO Home instance from others and
protects it from other users of this computer. Default: a new random ID on
each start, printed in the URL.

You can also set it with the
[`PLATFORMIO_HOME_SESSION_ID`](../environment-variables.md#envvar-PLATFORMIO_HOME_SESSION_ID)
environment variable.

:::warning

Anyone who knows the session ID, host and port can use your PlatformIO Home,
which reads and changes your files and runs programs. Other users of the
computer can see the command line of your processes: pass your own session ID
in the environment variable, not with this option.

:::

## Examples {#examples}

```bash
pio home
```

```text
  ___I_
 /\-_--\   PlatformIO Home
/  \_-__\
|[]| [] |  http://127.0.0.1:8008/session/5f0c1e9a2b7d4c3e8a6f1b2d9e7c4a10/
|__|____|_________________________________________________________________

Open PlatformIO Home in your browser by this URL => http://127.0.0.1:8008/session/5f0c1e9a2b7d4c3e8a6f1b2d9e7c4a10/
PlatformIO Home has been started. Press Ctrl+C to shutdown.
```
