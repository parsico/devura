# Devura 4.0.32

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

# Devura 4.0.31

- Keep the complete agent reply visible in Mobile Access after a task finishes in Local or Cloud mode.
- Reuse saved Secure Project Access entries from the access dialog and surface vault read failures.
- Show desktop provider icons, including custom API icons, and install Mobile Access as a web app.
- Open full previews from compact photo and file cards in Mobile Access.
- Restore full-width desktop chat tables and center shorter tables in Mobile Access.
- Avoid launching Edge for Devura Free requests on macOS to prevent its Keychain prompt.

# Devura 4.0.29

- Connect to Mobile Access over your local network or use Cloud with Premium.
- Read earlier replies and preview chat attachments on your phone in Local mode.
- Edit, reorder, pause and steer queued messages from Mobile Access.
- Sync your mobile theme with desktop and find models by provider or search.
- Save Project Instructions and store credentials separately in the encrypted project vault.
- Steer a message while the queue is paused and keep copy menus visible above the sidebar.

# Devura 4.0.28

- Refresh account connections on proxy changes and distinguish network errors from sign-in issues.
- Manage integrations in Models & Providers.
- Set optional DNS addresses and clean up saved proxy connections in bulk.
- Edit images in queued tasks and use a voice typing shortcut.
- Reduce repetitive chat context and batch independent file reads.
- Control radio visibility from Appearance and apply graphics preferences immediately.

# Devura 4.0.27

- Send messages immediately and stop tasks during connection or streaming.
- Manage shared desktop queues, attachments, questions and permissions from Mobile Access.
- View mobile tables and HTML, receive alerts and use synchronized chat settings.
- Reduce animation load while preserving the latest jelly logo and thinking dots.
- Pause computer control for questions and permissions, and bring Devura forward.
- Customize the companion name, spoken replies and optional name listening.
- Connect through WARP Masque or Iranian subscriptions with cancellable network recovery.
- Use polished navigation tooltips and five additional notification sounds.

# Devura 4.0.26

- Inspect local Devura storage by category, find large items, and move selected temporary files or diagnostic reports to Trash.
- Measure and clear the web cache from Settings without clearing browser cookies.
- Jump to the latest message using a centered, theme-colored button with animated dots while the Agent works.
- Add Pull and Open pull request to Source control alongside Push.
- Use Freepi from Models & Providers with its official API, automatic model discovery and clearer request errors.
- On Windows, show Tor connection progress and try official bridges when a direct connection stalls.
- Guide Agents to install Python dependencies in the project environment and verify Word documents before delivering them.

# Devura 4.0.25

- Send waiting tasks with the newly selected model for their conversation, while keeping the active turn on its current model.
- Limit project file and removal guards to active work in the affected workspace, so unrelated projects remain editable.
- Show the current Computer Use action above the chat composer and refresh desktop observations when control moves between tasks.
- Bound the wait for provider response headers, retry temporary connection failures and report when Devura's proxy is unavailable.
- Add Hard reset and Clear cache to the built-in browser tools.
- Ask whether to stop task-managed local preview servers after the task completes.

# Devura 4.0.24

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

# Devura 4.0.23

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

# Devura 4.0.22

- Fix Windows archive-update startup with an independent native launcher that survives application exit and runs PowerShell without detached console startup.
- Detect update helpers that exit before readiness, preserve startup diagnostics and keep the running application open when preparation fails.
- Verify the actual packaged Electron update handoff, replacement, backup and restart in release regression tests.
- Release finished hidden Agent browser tabs and reclaim idle views without closing user tabs or active work.
- Replace the continuously animated desktop halo with a lightweight static Computer Use indicator and narrow Windows drawing regions; close the desktop helper after the last task.
- Reduce private Chromium background services, serialize disposable screenshot renderers, cap offscreen capture at 15 fps and reuse readiness measurements while preserving original screenshot pixels.
- Generate commit subjects from actual changed lines and the selected model; commit renamed files together with their removed old paths.
- Render HTML website links as safe clickable chat links while preserving literal code and rejecting unsafe destinations.
- Display Devura Free consistently in model menus, expanded labels, tooltips and service errors without changing connection identifiers.
- Record verified native ACP file patches even when the service auto-approves edits, restoring completion change cards and conflict-checked Undo.
- Remove the 2 GB and 10,000-entry limits for disk-backed attachments; stream folder traversal and prevent recursive imports of attachment storage.
- Hide popup scrollbars while retaining mouse, touch and keyboard scrolling.
- Clean up private browser processes and temporary profiles after successful, cancelled or failed browser checks.

# Devura 4.0.21

- Fix Windows archive-update startup with an independent native launcher that survives application exit and runs PowerShell without detached console startup.
- Detect update helpers that exit before readiness, preserve startup diagnostics and keep the running application open when preparation fails.
- Verify the actual packaged Electron update handoff, replacement, backup and restart in release regression tests.
- Release finished hidden Agent browser tabs and reclaim idle views without closing user tabs or active work.
- Replace the continuously animated desktop halo with a lightweight static Computer Use indicator and narrow Windows drawing regions; close the desktop helper after the last task.
- Reduce private Chromium background services, serialize disposable screenshot renderers, cap offscreen capture at 15 fps and reuse readiness measurements while preserving original screenshot pixels.
- Generate commit subjects from actual changed lines and the selected model; commit renamed files together with their removed old paths.
- Render HTML website links as safe clickable chat links while preserving literal code and rejecting unsafe destinations.
- Display Devura Free consistently in model menus, expanded labels, tooltips and service errors without changing connection identifiers.
- Record verified native ACP file patches even when the service auto-approves edits, restoring completion change cards and conflict-checked Undo.
- Remove the 2 GB and 10,000-entry limits for disk-backed attachments; stream folder traversal and prevent recursive imports of attachment storage.
- Hide popup scrollbars while retaining mouse, touch and keyboard scrolling.
- Clean up private browser processes and temporary profiles after successful, cancelled or failed browser checks.

# Devura 4.0.20

- Release finished hidden Agent browser tabs and reclaim idle views without closing user tabs or active work.
- Replace the continuously animated desktop halo with a lightweight static Computer Use indicator and narrow Windows drawing regions; close the desktop helper after the last task.
- Reduce private Chromium background services, serialize disposable screenshot renderers, cap offscreen capture at 15 fps and reuse readiness measurements while preserving original screenshot pixels.
- Generate commit subjects from actual changed lines and the selected model; commit renamed files together with their removed old paths.
- Render HTML website links as safe clickable chat links while preserving literal code and rejecting unsafe destinations.
- Display Devura Free consistently in model menus, expanded labels, tooltips and service errors without changing connection identifiers.
- Record verified native ACP file patches even when the service auto-approves edits, restoring completion change cards and conflict-checked Undo.
- Remove the 2 GB and 10,000-entry limits for disk-backed attachments; stream folder traversal and prevent recursive imports of attachment storage.
- Hide popup scrollbars while retaining mouse, touch and keyboard scrolling.
- Clean up private browser processes and temporary profiles after successful, cancelled or failed browser checks.

# Devura 4.0.19

- Release finished hidden Agent browser tabs and reclaim idle views without closing user tabs or active work.
- Replace the continuously animated desktop halo with a lightweight static Computer Use indicator and narrow Windows drawing regions; close the desktop helper after the last task.
- Reduce private Chromium background services, serialize disposable screenshot renderers, cap offscreen capture at 15 fps and reuse readiness measurements while preserving original screenshot pixels.
- Generate commit subjects from actual changed lines and the selected model; commit renamed files together with their removed old paths.
- Render HTML website links as safe clickable chat links while preserving literal code and rejecting unsafe destinations.
- Display Devura Free consistently in model menus, expanded labels, tooltips and service errors without changing connection identifiers.
- Record verified native ACP file patches even when the service auto-approves edits, restoring completion change cards and conflict-checked Undo.
- Remove the 2 GB and 10,000-entry limits for disk-backed attachments; stream folder traversal and prevent recursive imports of attachment storage.
- Hide popup scrollbars while retaining mouse, touch and keyboard scrolling.
- Clean up private browser processes and temporary profiles after successful, cancelled or failed browser checks.

# Devura 4.0.18

- Copy sent images from their thumbnail or preview, and copy the currently selected gallery image without opening the message menu.
- Add Copy and Paste to the embedded browser context menu, with commands bound to the clicked tab and image/link copy actions.
- Stabilize proxy switching, failed connections and latency tests; wait for test cores to stop and prevent stale connection results.
- Keep proxy tests out of the shared operation queue and recover cleanly when an upstream response is interrupted.
- Deliver Agent text, tool progress and live command output while tasks run, including after Steer messages.
- Render the latest five conversation pages and ten activity tasks, with load-more controls for older history.
- Keep global, assigned-proxy and direct account routes separate, with blocked traffic when a required proxy is unavailable.
- Match confirmation and text-entry dialogs to the active theme, including theme changes while a dialog is open.
- Compact the Agent activity and progress panels; simplify the chat toolbar with a window action icon.
- Improve image copying and downloads, clickable project files, chat search and Windows internal update recovery.

# Devura 4.0.17

- Stabilize proxy switching, failed connections and latency tests; wait for test cores to stop and prevent stale connection results.
- Keep proxy tests out of the shared operation queue and recover cleanly when an upstream response is interrupted.
- Deliver Agent text, tool progress and live command output while tasks run, including after Steer messages.
- Render the latest five conversation pages and ten activity tasks, with load-more controls for older history.
- Keep global, assigned-proxy and direct account routes separate, with blocked traffic when a required proxy is unavailable.
- Match confirmation and text-entry dialogs to the active theme, including theme changes while a dialog is open.
- Compact the Agent activity and progress panels; simplify the chat toolbar with a window action icon.
- Improve image copying and downloads, clickable project files, chat search and Windows internal update recovery.

# Devura 4.0.16

- Browse chat images with previous and next buttons, arrow keys and a position counter while retaining zoom, drag and image copying.
- Generate images in Devura Free chat, save them with devura.me filenames and show Generating image while waiting.
- Enable Free image tools only for image requests and bound stalled requests so ordinary chat can recover.
- Organize projects into named groups with drag-and-drop, collapsible sections and single-line name dialogs.
- Deliver Steer messages at safe tool boundaries, preserve the current plan and place subsequent replies after the steering message.
- Show the running model in Agent activity and keep file-action feedback in floating tooltips instead of inline text.
- Clean up account menus, remove unused account slots and prevent duplicate connected Codex accounts.
- Revoke protected proxy connections when approvals change and block unsupported Antigravity internal-proxy routing.
- Keep Devura Free out of project model menus, correct portable update detection and preserve chat positioning while typing.

# Devura 4.0.15

- Keep saved Codex accounts visible when disconnected, renew expired sessions when possible and reconnect the selected account.
- Recover false Codex read-only refusals through Devura's workspace tools while preserving permissions and stopping on actual denials.
- Make settings synchronization manual by default, with separate upload and download actions and optional schedules of at least ten minutes.
- Move synchronization settings into a compact dialog and keep connected-account sharing optional.
- Show completed sentences during live responses without a word-by-word fade; preserve code, tables and saved partial progress.
- Remember Devura Free consent across restarts, prepare its private browser when needed and forward the active app proxy.
- Preserve Persian characters across Free response chunks and distinguish temporary throttling from exhausted usage limits.
- Verify bundled provider icons, native application startup, workspace access and update packages before publication.

# Devura 4.0.14

- Keep Steer available during active tasks and preserve the original task alongside new instructions.
- Start speech recognition only when needed and release its worker after recording; keep wake listening optional.
- Pause offscreen chat animations and move native speech startup away from the main application thread.
- Record managed child-process resource usage without blocking the interface.
- Verify native packaged applications before publishing Windows, macOS and Linux releases.
- Make connected-account synchronization optional and off by default on each device.
- Keep browser sign-in callbacks alive during account polling and synchronization.
- Repair empty settings dictionaries without changing real lists or deleting local settings.
- Detect Chrome, Edge, Chromium and Brave for Devura Free, with private browser preparation when needed.
- Guard Windows updates against leftover process locks and restore the previous application after failed installation.
- Validate macOS updates before quitting, keep unique backups and record installation failures.
- Allow native CLI executable selection on macOS and Linux.
- Preserve update diagnostics after restart.

# Devura 4.0.11 - 2026-12-07

- Connected-account synchronization is now optional and disabled by default on each device. Settings, themes, SSH, MCP, skills and plugins continue syncing independently.
- Fixed account-sync payload compatibility and protected active provider sign-ins from background synchronization and duplicate connection attempts.
- Fixed Codex local callback lifecycle and native CLI executable selection on macOS.
- Improved Windows update handoff, child-process cleanup, installer backup, rollback and recovery diagnostics.
- Improved macOS update staging, app validation, atomic replacement and recovery, including applications launched from mounted disk images.
- Devura Free can locate supported installed browsers or prepare its required browser automatically.
- Windows x64 installer and portable archive; native macOS Intel and Apple Silicon DMG and update archives.

# Devura 4.0.9


- Reduce browser overlay layout work during streamed responses.
- Preserve sent messages and keep model selections stable.
- Recall previous prompts with their attachments using Up and Down.
- Convert large pasted text into numbered files with editable, bidirectional previews.
- Add image cropping and Copy image actions.
- Prefer native account image generation when available.
- Refine glass avatar motion, progress bars and theme-colored text selection.
- Execute project implementation requests in project files instead of printing code.

Windows x64 installer and no-install ZIP. macOS Apple Silicon and Intel DMG/ZIP. Native runtime, file-write, speech and concurrent-chat checks are required before publication.

# Devura 4.0.8

Windows x64 and macOS Intel / Apple Silicon.

- Fix Windows internal updates across installation and temporary folders on different drives.
- Add full-page PNG screenshots for desktop, tablet and mobile, with a one-click option for all three.
- Remove repeated stability delays during full-page capture while waiting for images, fonts and loading overlays.
- Show capture status and a rotating spinner; correct question-mark separators.
- Keep link previews inside the chat and preserve the visible browser page behind menus.
- Continue annotation numbering across staged attachments and saved conversation history.
- Place HTML visual controls in their own row and align the avatar with the visual heading in Persian and English.
- Restore the full-size glass Assistant logo, theme colors and activity states.

Windows: installer and complete no-install ZIP. macOS: DMG and ZIP for Intel (x64) and Apple Silicon (ARM64).

Windows binaries are not publisher-signed. macOS packages use ad-hoc signatures and are not Apple-notarized.

# Devura 4.0.7

Windows x64 and macOS Intel / Apple Silicon.

- Add local freeze diagnostics with correlated CPU profiles, process memory, event-loop delay, task phases and exact build fingerprints.
- Keep profiling windows and diagnostic retention bounded. No deliberate collection of chat bodies, API keys, screenshots or heap dumps; profiles can include local source paths and function names.
- Pin Copilot response language through automatic recovery and keep private thought events separate from public messages.
- Restore glass avatars, theme colors and message bounds aligned with the composer.
- Throttle hidden browser pages and avoid overlapping status polling.
- Continue incomplete HTML even when the provider incorrectly reports a normal stop.
- Show short streamed replies immediately instead of holding their final characters until completion.
- Restore the Restart Devura button after graphics optimization changes.

Windows: installer and complete no-install ZIP. macOS: DMG and ZIP for Intel (x64) and Apple Silicon (ARM64).

Windows binaries are not publisher-signed. macOS packages use ad-hoc signatures and are not Apple-notarized.

# Devura 4.0.6

Windows x64 and macOS Intel / Apple Silicon.

- Continue length-limited responses automatically and keep the configured output budget in Light mode.
- Recover reasoning-only output limits without dropping unfinished HTML or code.
- Render standard HTML answers as previews with working Code / Preview and enlarged popup controls.
- Replace interface avatar WebGL rendering with lightweight vector graphics; keep historical avatars static.
- Keep model choices visible and align mode sliders and provider setting descriptions.
- Open independent new chats and new project dialogs.
- Add FreeModel with its supplied logo.

Windows: installer and complete no-install ZIP. macOS: DMG and ZIP for Intel (x64) and Apple Silicon (ARM64).

Windows binaries are not publisher-signed. macOS packages use ad-hoc signatures and are not Apple-notarized.

# Devura 4.0.5

Windows x64 and macOS Intel / Apple Silicon.

- Preserve unfinished Agent replies and tool progress when the app closes. Retry continues saved work.
- Fix HTML visual Code / Preview switching and syntax highlighting.
- Open enlarged visuals in a centered popup, with visible controls clear of the window buttons.
- Restore visual toolbar hover controls.
- Fix the Assistant popup, theme colors and settings layout.
- Preserve model and effort selections in new chats.

Windows: installer and complete no-install ZIP. macOS: DMG and ZIP for Intel (x64) and Apple Silicon (ARM64).

Windows binaries are not publisher-signed. macOS packages use ad-hoc signatures and are not Apple-notarized.

# Changelog

## 4.0.10

Cross-device account synchronization for themes, preferences, model providers, proxy configurations and portable account sessions.
Encrypted SSH server settings, MCP configuration, skill files and plugin configuration synchronization.
Conflict detection preserves offline edits and keeps account data separate.
Updated appearance themes, model picker, Devura Free Chat restrictions and Premium connection handling.
Windows x64 installer and no-install archive. Native macOS Intel and Apple Silicon DMG and update archives.


## 4.0.4

Desktop update for Windows x64 and macOS Intel / Apple Silicon.

- Improve connected GitHub, Vercel and Cloudflare publishing and credential refresh.
- Accept large reference images and prepare pasted images in a background worker.
- Send attachments with steering messages and preserve queued work.
- Add isolated HTML/CSS/JavaScript visuals inside chat.
- Fix model effort selection, account recovery and project icon selection.
- Align Agent responses, show waiting status and reduce repeated verification.
- Disable interface motion in Optimize mode and reuse Agent browser tabs.
- Improve desktop screenshots, tool image delivery and Computer Use input handling.

Windows: installer and complete no-install ZIP. macOS: DMG and ZIP for x64 and ARM64.

Windows binaries are not publisher-signed. macOS packages use ad-hoc signatures and are not Apple-notarized.


## 4.0.3

- Add visual palettes, tables, matrices, periodic tables and connected diagrams.
- Render validated visual JSON wrappers and individual blocks.
- Bound Activity detail rendering and defer closed full-result sections.
- Preserve responses across queued messages and steering.
- Fix queue holds, Steer readiness and premature publishing deadlines.
- Reduce repeated project setup and small-file buffer allocations.
- Improve link preview layering, notification navigation and dictation controls.
- Add native architecture builds for macOS Intel and Linux x64/ARM64. Native Windows ARM64 remains unpublished pending packaged Agent validation.

[Full release history](https://github.com/parsico/devura/releases).
