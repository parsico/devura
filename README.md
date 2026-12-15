<p align="center"><img src="assets/brand.png" width="80" alt="Devura"></p>
<h1 align="center">Devura</h1>
<p align="center"><strong>AI coding workspace · Windows · macOS · Linux</strong></p>
<p align="center"><a href="https://devura.me">Website</a> · <a href="docs/README.md">Documentation</a> · <a href="https://github.com/parsico/devura/releases">Releases</a> · <a href="https://github.com/parsico/devura/issues/new/choose">Report an issue</a></p>
<p align="center"><a href="README.md">English</a> · <a href="README.fa.md">فارسی</a></p>
<p align="center"><img src="https://img.shields.io/github/v/release/parsico/devura?label=Release&amp;color=b6cdeb&amp;labelColor=111b29" alt="Latest release"> <img src="https://img.shields.io/github/downloads/parsico/devura/total?color=a8cf8e&amp;labelColor=111b29" alt="Release downloads"> <a href="https://github.com/parsico/devura/stargazers"><img src="https://img.shields.io/github/stars/parsico/devura?color=e8ca7b&amp;labelColor=111b29" alt="GitHub stars"></a></p>

Devura brings your AI models, coding accounts, project files, editor, terminal and browser into one desktop workspace. Work in Persian or English, follow real tool activity, and keep each conversation's model and draft independent. 

![Devura project workspace with editor, conversation and tools](docs/images/workspace.png)

### What's new in 4.0.24

- Fix an Electron shutdown error when a Devura browser tab has already been closed, and safely clean up the remaining tabs on exit.
- Choose and save the provider and model independently for each Agent step in the Devura Workflow editor.
- Load specialist Agent tools on demand in compact contexts to preserve room for history and image references.
- Preserve previous Agent replies and attachments across new messages, queued tasks and stale conversation updates; keep complete final answers and collapse only identified progress.
- Restore conflict-checked Undo, serialize concurrent task snapshots and prevent no-op tasks from blocking earlier changes.
- Add automatic API model discovery and manual model IDs, native Xingchi Codex routing and isolated custom-provider account settings.
- Improve missing-usage API estimates with local BPE tokenization in an on-demand worker; keep provider reports and estimates separate.
- Insert dictation at the caret or replace selected text; support text and image drag-and-drop in chat and task editors.
- Fix copying and downloading sent screenshots and retain image navigation and attachment previews.
- Ask before enabling automatic timeout continuation, exclude quota and manual stops, and notify when active tasks are interrupted.
- Keep the Computer Use indicator stable between actions, pause on detected user intervention and offer a return-control confirmation.
- Provide signed-in profile names to the assistant with response-language guidance and honor project accent colors as design defaults.
- Generate conversation titles from project goals and conversation context while preserving manually assigned titles.
- Unify themed prompts and action buttons, smooth positioned dropdowns, align model labels and compact progress panels.
- Include the verified Windows update launcher and existing native platform startup, updater and Agent release checks.


## Download Devura
Download versions for each platform are listed below.


<p><a href="https://github.com/parsico/devura/releases/download/v4.0.24/Devura-Setup-4.0.24.exe"><img src="docs/badges/windows-download.svg" alt="Devura 4.0.11 for Windows"></a> <a href="https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-macos-arm64.dmg"><img src="docs/badges/macos-download.svg" alt="Devura 4.0.11 for macOS"></a> <a href="https://github.com/parsico/devura/releases/tag/v4.0.24"><img src="docs/badges/linux-download.svg" alt="Devura 4.0.3 for Linux"></a></p>

| System | Processor | Downloads |
| --- | --- | --- |
| Windows | x64 | [Installer](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-Setup-4.0.24.exe) · [No-install ZIP](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-no-install-x64.zip) |
| macOS | Apple Silicon | [DMG](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-macos-arm64.dmg) · [ZIP](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-macos-arm64.zip) |
| macOS | Intel x64 | [DMG](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-macos-x64.dmg) · [ZIP](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-macos-x64.zip) |
| Linux | x64 | [AppImage](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-linux-x64.AppImage) · [deb](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-linux-x64.deb) · [rpm](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-linux-x64.rpm) · [tar.gz](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-linux-x64.tar.gz) |
| Linux | ARM64 | [AppImage](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-linux-arm64.AppImage) · [deb](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-linux-arm64.deb) · [rpm](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-linux-arm64.rpm) · [tar.gz](https://github.com/parsico/devura/releases/download/v4.0.24/Devura-4.0.24-linux-arm64.tar.gz) |

Native Windows ARM64 packages are not included: packaged Agent validation has not passed.

Verify files against `SHA256SUMS.txt` on the release. Keep the complete application folder when using a no-install archive. [Installation guide](docs/installation.md).

## One workspace, connected tools

| Capability | What you can do |
| --- | --- |
| Projects and conversations | Work with local folders, independent chats, queues and per-chat model choices. |
| Coding accounts and model APIs | Connect supported Codex, Claude Code, Antigravity or Copilot accounts, or configure a model provider. |
| Editor, terminal and browser | Inspect and edit source, run commands and verify the rendered application. |
| Visual chat | Read real color swatches, diagrams, charts and structured comparisons inside the conversation. |
| Activity and background jobs | Inspect tool calls, results, failures and reported transfer progress. |
| Voice | Dictate Persian and English locally; control listening separately from sending. |
| Skills and plugins | Add project guidance and connected capabilities relevant to your task. |

Connected services have their own availability, pricing and usage limits. Generated code, data and diagrams still require review.

## Quick start

1. Install the matching package for your operating system and processor.
2. Connect an account or provider in **Models & Providers**.
3. Choose a project folder and model, set an appropriate access mode, and send your task.
4. Inspect Activity and verify the files or running page before publishing changes.

## Visual chat in 4.0.3

The following screenshots use isolated demonstration data, not private user conversations.

![Devura visual chat with color-coded periodic elements and palette swatches](docs/images/visual-chat-4.0.3.png)

![Devura flowchart with terminators, input/output, a decision, storage and labeled branches](docs/images/flowchart-4.0.3.png)

## A closer look

Screenshots use a local demonstration workspace. Account status and service availability depend on your setup.

![Devura on macOS Apple Silicon](docs/images/macos-apple-silicon.png)

| Code editor & IntelliSense | Coding Agent accounts |
| :---: | :---: |
| ![Devura TypeScript code editor with syntax highlighting and project tools](docs/images/code-editor.png) | ![Codex, Claude Code, Antigravity and GitHub Copilot account integrations](docs/images/coding-accounts.png) |

| Plugin Marketplace | Skills Marketplace |
| :---: | :---: |
| ![Devura plugin marketplace with MCP-powered developer tools](docs/images/plugin-marketplace.png) | ![Discover and install project skills from skills.sh](docs/images/skills-marketplace.png) |

| Themes & personalization | Model providers |
| :---: | :---: |
| ![Devura desktop themes and appearance settings](docs/images/appearance.png) | ![AI model provider configuration in Devura](docs/images/model-providers.png) |

| Network & proxy profiles | Project conversations |
| :---: | :---: |
| ![Devura proxy profiles and network subscription settings](docs/images/network-profiles.png) | ![AI project conversation with file references and message composer](docs/images/chat.png) |

<p align="center"><a href="docs/SCREENSHOTS.md">View the full screenshot gallery &nearr;</a></p>

## Compatibility and trust

Windows 10/11 and macOS 13.5+ are supported targets; Linux packages require glibc 2.35+. No 32-bit packages are provided. Native computer control is available on Windows and on macOS 15+; macOS needs Screen Recording and Accessibility permission. Linux uses browser automation and local command tools.

macOS builds are ad-hoc signed and not Apple notarized. Windows installers are not Authenticode signed. Download from official releases and verify checksums.

This repository contains distributions, documentation and a UI preview; it does **not** contain the full desktop application source. See [LICENSE](LICENSE) and packaged component notices. Devura is not affiliated with the connected account or model vendors.

## Documentation and community

[Install](docs/installation.md) · [Capabilities](docs/capabilities.md) · [Troubleshooting](docs/troubleshooting.md) · [Contribute](CONTRIBUTING.md) · [Security](SECURITY.md)

For a bug report, include the version, OS, architecture, reproduction steps and redacted evidence. If Devura is useful to you, [star the repository](https://github.com/parsico/devura/stargazers) or share a verified workflow. Please do not post credentials or private project files.
