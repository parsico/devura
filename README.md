<p align="center"><img src="assets/brand.png" width="80" alt="Devura"></p>
<h1 align="center">Devura</h1>
<p align="center"><strong>AI coding workspace · Windows · macOS · Linux</strong></p>
<p align="center"><a href="https://devura.me">Website</a> · <a href="docs/README.md">Documentation</a> · <a href="https://github.com/parsico/devura/releases">Releases</a> · <a href="https://github.com/parsico/devura/issues/new/choose">Report an issue</a></p>
<p align="center"><a href="README.md">English</a> · <a href="README.fa.md">فارسی</a></p>
<p align="center"><img src="https://img.shields.io/github/v/release/parsico/devura?label=Release&amp;color=b6cdeb&amp;labelColor=111b29" alt="Latest release"> <img src="https://img.shields.io/github/downloads/parsico/devura/total?color=a8cf8e&amp;labelColor=111b29" alt="Release downloads"> <a href="https://github.com/parsico/devura/stargazers"><img src="https://img.shields.io/github/stars/parsico/devura?color=e8ca7b&amp;labelColor=111b29" alt="GitHub stars"></a></p>

Use one desktop workspace to write and test code, build firmware and produce a product video with 3D assets, music and narration. Follow the same project and manage its queue from your phone.

![Project chat and file inspector](docs/images/workspace.png)

## What can you build in Devura?

| Start with | Work in Devura | Take away |
| --- | --- | --- |
| A repository and a bug report | Trace a failing case, edit the implementation and rerun the test in the same workspace | A reviewable diff and test results |
| A logo and a product story | Animate a 2D layout or light a 3D scene, mix audio and render with FFmpeg | An MP4 clip up to 60 seconds long |
| A screen recording | Inspect a six-frame storyboard, trim the recording and time captions to speech | A storyboard PNG and an edited MP4 |
| A soundtrack brief | Synthesize instrumental music and effects offline or request speech from a connected voice service | WAV or MP3 audio |
| A sketch or product reference | Generate or edit an image, or build a model with named parts in Blender | A PNG or a GLB with editable Blender source |
| A USB board | Find libraries, compile for a specific target and confirm the board and port before flashing | Firmware and compiler output |
| An Android app | Select a connected device, install an approved APK, launch the package and read process logs | A reproducible device test |

[Explore the hands-on guide](docs/workbench.md) · [Browse the desktop gallery](docs/SCREENSHOTS.md) · [Check requirements and limits](docs/capabilities.md)

## What's new in 4.0.32

- Native account image generation is enabled when supported by the connected provider, independently of the shared image API.
- Send a project folder directly to another signed-in Devura device on your local network.
- Project Instructions lists masked login details from user and agent messages in this project.
- Typing and streaming replies in long chats now require less rendering work.
- Mobile Access shows live tasks and lets you answer agent questions and approval requests.
- Final replies are preserved when a task ends during streaming or after recovery.
- Updates wait for active tasks and resume the queue after restart unless paused manually.
- Search chats by project and switch between all, pinned and archived conversations.
- Computer Use has larger live text, centered minimization and updated macOS support.
- Antigravity sign-in uses separate local data and supports Google verification links.
- Undo and redo image edits with keyboard shortcuts and preview hex colors in chat.


## Download Devura
Download versions for each platform are listed below.

<p><a href="https://github.com/parsico/devura/releases/download/v4.0.32/Devura-Setup-4.0.32.exe"><img src="docs/badges/windows-download.svg" alt="Devura for Windows"></a> <a href="https://github.com/parsico/devura/releases/download/v4.0.32/Devura-4.0.32-macos-arm64.dmg"><img src="docs/badges/macos-download.svg" alt="Devura for macOS"></a> <a href="https://github.com/parsico/devura/releases/tag/v4.0.31"><img src="docs/badges/linux-download.svg" alt="Devura for Linux"></a></p>

| System | Processor | Downloads |
| --- | --- | --- |
| Windows | x64 | [Installer](https://github.com/parsico/devura/releases/download/v4.0.32/Devura-Setup-4.0.32.exe) · [No-install ZIP](https://github.com/parsico/devura/releases/download/v4.0.32/Devura-4.0.32-no-install-x64.zip) |
| macOS | Apple Silicon | [DMG](https://github.com/parsico/devura/releases/download/v4.0.32/Devura-4.0.32-macos-arm64.dmg) · [ZIP](https://github.com/parsico/devura/releases/download/v4.0.32/Devura-4.0.32-macos-arm64.zip) |
| macOS | Intel x64 | [DMG](https://github.com/parsico/devura/releases/download/v4.0.32/Devura-4.0.32-macos-x64.dmg) · [ZIP](https://github.com/parsico/devura/releases/download/v4.0.32/Devura-4.0.32-macos-x64.zip) |
| Linux | x64 | [AppImage](https://github.com/parsico/devura/releases/download/v4.0.31/Devura-4.0.31-linux-x64.AppImage) · [deb](https://github.com/parsico/devura/releases/download/v4.0.31/Devura-4.0.31-linux-x64.deb) · [rpm](https://github.com/parsico/devura/releases/download/v4.0.31/Devura-4.0.31-linux-x64.rpm) · [tar.gz](https://github.com/parsico/devura/releases/download/v4.0.31/Devura-4.0.31-linux-x64.tar.gz) |
| Linux | ARM64 | [AppImage](https://github.com/parsico/devura/releases/download/v4.0.31/Devura-4.0.31-linux-arm64.AppImage) · [deb](https://github.com/parsico/devura/releases/download/v4.0.31/Devura-4.0.31-linux-arm64.deb) · [rpm](https://github.com/parsico/devura/releases/download/v4.0.31/Devura-4.0.31-linux-arm64.rpm) · [tar.gz](https://github.com/parsico/devura/releases/download/v4.0.31/Devura-4.0.31-linux-arm64.tar.gz) |

Native Windows ARM64 packages are not included: packaged Agent validation has not passed.

Verify files against `SHA256SUMS.txt` on the release. Keep the complete application folder when using a no-install archive. [Installation guide](docs/installation.md).

## One workspace, connected tools

| Capability | What you can do |
| --- | --- |
| Projects and conversations | Work with local folders, independent chats, queues and per-chat model choices. |
| Mobile Access | Follow live replies, read earlier messages and edit, reorder or pause the desktop queue from your phone. |
| Project Instructions and Secure Project Access | Save project conventions and reuse named connections through the secure prompt. |
| Workflows and SSH | Design workflows on a canvas and manage SSH server connections. |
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

## Continue on your phone

Open **Mobile Access** and keep the desktop app running. For Local mode, connect both devices to the same trusted network, scan the QR code and approve pairing. Local uses unencrypted HTTP. Cloud requires Premium.

Tap a compatible attachment in Local mode to preview it. Choose **Install web app** in the sidebar for installation options.

| Mobile Access on a trusted local network | TypeScript editor and terminal |
| --- | --- |
| ![Mobile Access on a trusted local network](docs/images/mobile-access.png) | ![TypeScript editor and terminal](docs/images/code-editor.png) |

Captured on Windows with Devura 4.0.31 using a sample project and conversation. [View all nine screenshots](docs/SCREENSHOTS.md)

## Compatibility and trust

Windows 10/11 and macOS 13.5+ are supported targets; Linux packages require glibc 2.35+. No 32-bit packages are provided. Native computer control is available on Windows and on macOS 15+; macOS needs Screen Recording and Accessibility permission. Linux uses browser automation and local command tools.

macOS builds are ad-hoc signed and not Apple notarized. Windows installers are not Authenticode signed. Download from official releases and verify checksums.

This repository contains distributions, documentation and a UI preview; it does **not** contain the full desktop application source. See [LICENSE](LICENSE) and packaged component notices. Devura is not affiliated with the connected account or model vendors.

## Documentation and community

[Install](docs/installation.md) · [Capabilities](docs/capabilities.md) · [Troubleshooting](docs/troubleshooting.md) · [Contribute](CONTRIBUTING.md) · [Security](SECURITY.md)

For a bug report, include the version, OS, architecture, reproduction steps and redacted evidence. If Devura is useful to you, [star the repository](https://github.com/parsico/devura/stargazers) or share a verified workflow. Please do not post credentials or private project files.
