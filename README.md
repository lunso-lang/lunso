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

## Build & Test

```sh
make
make test
make install
```
