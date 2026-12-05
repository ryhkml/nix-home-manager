# Nix Home Manager

This repository holds my Home Manager config for Fedora. It contains one `home.nix` file, the Neovim config in Lua, and the usual overengineered dotfiles.

## Setup

The config uses flakes, not `nix-channel`. `flake.lock` pins every input. The flake declares only `x86_64-linux`.

1. Install Nix and enable flakes:

    ```sh
    curl --proto '=https' --tlsv1.2 -L https://nixos.org/nix/install | sh -s -- --no-daemon
    . ~/.nix-profile/etc/profile.d/nix.sh
    mkdir -p ~/.config/nix
    echo "experimental-features = nix-command flakes" >> ~/.config/nix/nix.conf
    ```

    On immutable distros such as Silverblue, use the [Determinate Systems installer](https://github.com/DeterminateSystems/nix-installer) instead. This installer enables flakes for you.

2. Clone the repository and set your username:

    ```sh
    git clone https://github.com/ryhkml/nix-home-manager ~/.config/home-manager
    cd ~/.config/home-manager
    sed -i "s/username = \"ryhkml\"/username = \"$USER\"/" flake.nix
    ```

    The `username` value in `flake.nix` must match the output of `whoami`. The flake uses this value as the configuration name. It also sets `home.username` and `home.homeDirectory` to `/home/<username>`.

3. Build and activate:

    ```sh
    nix build .#homeConfigurations.$USER.activationPackage
    ./result/activate
    ```

4. Update the inputs and apply the config:

    ```sh
    nix flake update
    home-manager switch --flake .#$USER
    ```

5. Upgrade Nix with the profile path:

    ```sh
    nix upgrade-nix --profile ~/.local/state/nix/profiles/profile
    ```

    Do not omit `--profile`. Without it, Nix 2.35 writes its generations to `~/.nix-profile` and changes that link into a relative `.nix-profile-N-link`. After that, `nix-collect-garbage -d` scans all of `$HOME`. On a host with podman, the scan fails with `symlink_status: Permission denied`. To repair the profile, run:

    ```sh
    nix-env --profile ~/.local/state/nix/profiles/profile --set "$(readlink -f ~/.nix-profile)"
    ln -sfn ~/.local/state/nix/profiles/profile ~/.nix-profile
    ```

## Packages

The config installs these CLIs, language servers, formatters, linters, and a few plugins.

### A

1. [act](https://nektosact.com) - Run GitHub Actions locally
1. [air](https://github.com/air-verse/air) - Live reload for Go apps
1. [asciiquarium-transparent](https://github.com/nothub/asciiquarium) - Aquarium/sea animation in ASCII art
1. [asm-lsp](https://github.com/bergercookie/asm-lsp) - LSP for Assembly
1. [asmfmt](https://github.com/klauspost/asmfmt) - Formatter for Assembly
1. [astro-language-server](https://github.com/withastro/astro/tree/main/packages/language-tools) - LSP for Astro
1. [astyle](https://astyle.sourceforge.net) - Formatter, used here only for Java

### B

1. [bash-language-server](https://github.com/bash-lsp/bash-language-server) - LSP for Bash
1. [bat](https://github.com/sharkdp/bat) - Alternative to _cat_
1. [binsider](https://github.com/orhun/binsider) - Terminal UI that analyzes executables
1. [binwalk](https://github.com/ReFirmLabs/binwalk) - Firmware analysis tool
1. [black](https://github.com/psf/black) - Formatter for Python
1. [btop](https://github.com/aristocratos/btop) - Resource monitor
1. [bun](https://bun.sh) - JavaScript runtime, bundler, test runner, and package manager

### C

1. [cmus](https://cmus.github.io) - Console music player for Unix-like operating systems
1. [codegraph](https://github.com/colbymchenry/codegraph) - Symbol and call graph index of a codebase for AI code assistants

### D

1. [direnv](https://direnv.net) - Sets environment variables for each directory
1. [docker-language-server](https://github.com/docker/docker-language-server) - LSP for Docker Compose
1. [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server) - LSP for Dockerfile
1. [dsh](https://github.com/deepseek-ai/deepseek-harness) - DeepSeek Harness, an agent harness where everything is a plugin
1. [duf](https://github.com/muesli/duf) - Shows disk usage and free space. Alternative to _df_

### E

1. [editorconfig](https://editorconfig.org) - Enforces consistent coding styles across editors and IDEs
1. [exiftool](https://exiftool.org) - Reads and writes file metadata

### F

1. [fastfetch](https://github.com/fastfetch-cli/fastfetch) - Shows system information, like Neofetch
1. [fd](https://github.com/sharkdp/fd) - Alternative to _find_
1. [fff-mcp](https://github.com/dmtrKovalenko/fff) - File search MCP server for AI code assistants
1. [file](https://darwinsys.com/file) - Shows the type of files
1. [firebase](https://firebase.google.com/docs/cli) - Firebase CLI
1. [fish](https://fishshell.com) - Interactive command line shell
1. [fishPlugins.autopair](https://github.com/jorgebucaran/autopair.fish) - Completes matching pairs in the fish command line
1. [fzf](https://github.com/junegunn/fzf) - Command line fuzzy finder

### G

1. [gcloud](https://cloud.google.com/sdk/docs/install) - Google Cloud CLI
1. [ghidra](https://ghidra-sre.org) - Software reverse engineering (SRE) suite of tools
1. [ghostty](https://ghostty.org) - Terminal emulator with a native UI
1. [go](https://go.dev) - The Go programming language
1. [go-migrate](https://github.com/golang-migrate/migrate) - CLI and Go library that runs database migrations
1. [gopls](https://pkg.go.dev/golang.org/x/tools/gopls) - LSP for Go
1. [govulncheck](https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck) - Go vulnerability checker
1. [gping](https://github.com/orf/gping) - Ping with a graph

### H

1. [hclfmt](https://github.com/hashicorp/hcl/tree/main/cmd/hclfmt) - Formatter for HCL
1. [hey](https://github.com/rakyll/hey) - HTTP load generator that replaces ApacheBench (ab)
1. [hopper](https://www.hopperapp.com) - macOS and Linux disassembler
1. [htmx-lsp](https://github.com/ThePrimeagen/htmx-lsp) - LSP for HTMX
1. [huggingface-hub](https://github.com/huggingface/huggingface_hub) - CLI and Python library for HuggingFace Hub
1. [hyperfine](https://github.com/sharkdp/hyperfine) - Command line benchmarking tool

### I

1. [id3v2](https://id3v2.sourceforge.net) - Command line editor for id3v2 tags
1. [isort](https://pycqa.github.io/isort) - Formatter for Python imports

### J

1. [jq](https://jqlang.github.io/jq) - Command line JSON processor

### K

1. [k6](https://k6.io) - Load testing tool, written in Go, with tests in JavaScript

### L

1. [lazydocker](https://github.com/jesseduffield/lazydocker) - Terminal UI for Docker
1. [lazygit](https://github.com/jesseduffield/lazygit) - Terminal UI for git commands
1. [lazysql](https://github.com/jorgerojas26/lazysql) - Cross-platform terminal UI to manage databases, written in Go
1. [lua](https://www.lua.org) - The Lua programming language
1. [lua-language-server](https://github.com/LuaLS/lua-language-server) - LSP for Lua

### M

1. [markitdown](https://github.com/microsoft/markitdown) - Converts files and office documents to Markdown
1. [minify](https://go.tacodewolff.nl/minify) - Minifier for web formats
1. [mysql](https://www.mysql.com) - Open source relational database

### N

1. [neovim](https://www.neovim.io) - Extensible text editor based on Vim
1. [nginx-config-formatter](https://github.com/slomkowski/nginx-config-formatter) - Formatter for nginx config
1. [nil](https://github.com/oxalica/nil) - LSP for Nix
1. [nix-prefetch-git](https://github.com/NixOS/nixpkgs/blob/nixos-unstable/pkgs/tools/package-management/nix-prefetch-scripts/default.nix) - Gets source hashes for `fetchgit`
1. [nixfmt](https://github.com/NixOS/nixfmt) - Formatter for Nix
1. [nixgl](https://github.com/nix-community/nixGL) - Wrapper that runs OpenGL applications from Nix
1. [nodejs](https://nodejs.org/en) - JavaScript runtime built on the V8 engine

### O

1. [obscura](https://github.com/h4ckf0r0day/obscura) - Headless browser for AI agents and web scraping
1. [onefetch](https://github.com/o2sh/onefetch) - Shows a Git repository summary in your terminal

### P

1. [php](https://www.php.net) - General-purpose scripting language
1. [playwright](https://playwright.dev) - Framework for web testing and automation
1. [pnpm](https://pnpm.io) - Package manager for Node.js that saves disk space
1. [podman-compose](https://github.com/containers/podman-compose) - Implementation of docker-compose with podman backend
1. [postgresql](https://www.postgresql.org) - Open source relational database
1. [prettier](https://prettier.io) - Formatter for HTML, CSS, JS, TS, JSON, Markdown, Astro, and Svelte
1. [puppeteer-cli](https://github.com/JarvusInnovations/puppeteer-cli) - Command line wrapper for Puppeteer that makes PDF prints and PNG screenshots
1. [pyright](https://github.com/microsoft/pyright) - LSP for Python

### Q

1. [qpdf](https://qpdf.sourceforge.io) - Changes the structure of PDF files and keeps their content

### R

1. [rea](https://github.com/morluto/rea) - Reverse engineer anything from your terminal or agent with one CLI and MCP server
1. [ripgrep](https://github.com/BurntSushi/ripgrep) - Searches directories recursively for a regex pattern
1. [rlwrap](https://github.com/hanslub42/rlwrap) - A readline wrapper
1. [rtk](https://github.com/rtk-ai/rtk) - Reduces LLM token consumption by 60-90% on common dev commands
1. [rust-analyzer](https://rust-analyzer.github.io) - LSP for Rust
1. [rustfmt](https://github.com/rust-lang/rustfmt) - Formatter for Rust
1. [rustup](https://www.rustup.rs) - Rust toolchain installer

### S

1. [selene](https://github.com/Kampfkarren/selene) - Linter for Lua
1. [shellcheck](https://hackage.haskell.org/package/ShellCheck) - Shell script analysis tool
1. [shfmt](https://github.com/mvdan/sh) - Formatter for Shell
1. [stylua](https://github.com/johnnymorganz/stylua) - Formatter for Lua
1. [svelte-language-server](https://github.com/sveltejs/language-tools) - LSP for Svelte

### T

1. [tailwindcss-language-server](https://github.com/tailwindlabs/tailwindcss-intellisense) - LSP for Tailwind CSS
1. [taplo](https://taplo.tamasfe.dev) - TOML toolkit written in Rust
1. [tesseract](https://github.com/tesseract-ocr/tesseract) - OCR engine
1. [tmux](https://github.com/tmux/tmux) - Terminal multiplexer
1. [tokei](https://github.com/XAMPPRocky/tokei) - Counts lines of code
1. [tree-sitter](https://github.com/tree-sitter/tree-sitter) - Parser generator tool and an incremental parsing library
1. [typescript](https://www.typescriptlang.org) - JavaScript with syntax for types
1. [typescript-language-server](https://github.com/typescript-language-server/typescript-language-server) - LSP for TypeScript using tsserver

### U

1. [ueberzugpp](https://github.com/jstkdng/ueberzugpp) - Shows images in terminal emulators
1. [unar](https://theunarchiver.com) - Archive unpacker program
1. [uv](https://docs.astral.sh/uv) - Python package and project manager

### V

1. [vscode-langservers-extracted](https://github.com/hrsh7th/vscode-langservers-extracted) - LSP extracted from VS Code only for HTML/CSS/JSON/ESLint

### W

1. [weathr](https://github.com/veirt/weathr) - Shows the weather in your terminal
1. [wrk](https://github.com/wg/wrk) - HTTP benchmarking tool

### Y

1. [yaml-language-server](https://github.com/redhat-developer/yaml-language-server) - LSP for YAML
1. [yamlfmt](https://github.com/google/yamlfmt) - Formatter for YAML
1. [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Command line tool to download videos from YouTube and other sites

### Z

1. [zoxide](https://github.com/ajeetdsouza/zoxide) - Alternative to _cd_ that remembers the directories you use most

## Uninstalling Nix and Home Manager (single-user)

First, remove the links that Home Manager made in `$HOME`. If you skip this step, the links point to nothing after you remove `/nix`.

```sh
home-manager uninstall
```

Then remove everything that Nix created:

```sh
rm -rf ~/.cache/nix \
    ~/.config/nix ~/.config/home-manager \
    ~/.local/share/nix ~/.local/share/home-manager \
    ~/.local/state/nix ~/.local/state/home-manager \
    ~/.nix-channels ~/.nix-defexpr ~/.nix-profile
sudo rm -rf /nix
```

Then remove these lines from `.bashrc` and `.bash_profile`:

```sh
# .bash_profile
if [ -e /home/user/.nix-profile/etc/profile.d/nix.sh ]; then . /home/user/.nix-profile/etc/profile.d/nix.sh; fi
# .bashrc
. "$HOME"/.nix-profile/etc/profile.d/nix.sh
```
