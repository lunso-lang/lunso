# lunso

Official project manager and toolchain installer for the Lunso programming language.

## Features

- **Toolchain management**:
  - `lunso install [--version <tag>] [--add-to-path] [--no-lsp]` — installs `lunsoc`, `std/`, `std-linux-x86_64.o`, and `lunso-lsp` into `~/.local/bin` and `~/.local/share/lunso`.
  - `lunso update` — updates to the latest release.
  - `lunso path` — adds `~/.local/bin` to your shell config (`bash`, `zsh`, or `fish`).
  - `lunso doctor` — checks toolchain, `std`, `qbe`, `cc`, and `PATH`.
- **Project workflow** (`lunso.toml`):
  - `lunso new <name>` / `lunso init [name]`
  - `lunso build` / `lunso run` / `lunso check`

## Quick Install

Download the latest `lunso-linux-x86_64` binary from [Releases](https://github.com/lunso-lang/lunso/releases) and run:

```sh
chmod +x lunso-linux-x86_64
./lunso-linux-x86_64 install --add-to-path
```

## Build & Test

Requires `lunsoc >= 0.6.2`, `qbe >= 1.3`, `cc`, `make`, and `python3`:

```sh
make LUNSO=/path/to/lunsoc
make test LUNSO=/path/to/lunsoc
make install
```
