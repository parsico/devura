# A practical guide to Devura

[فارسی](workbench.fa.md) · [Overview](../README.md) · [Installation](installation.md) · [Tool limits](capabilities.md)

These examples use a sensor dashboard as a shared project. Try each one independently with your own files. The paths and prompts are examples. Tool availability depends on your access mode, installed software and connected services.

## 1. Set up the workspace

Open the folder containing the dashboard and its firmware. Give the web interface, board code and launch video separate chats so each keeps its drafts, model selection and queue. The chats share files on disk. Finish one edit before asking another chat to change the same file.

- **Project Instructions** holds recurring rules such as “Use the existing package manager. Run the dashboard tests after UI changes. Never flash a board during a build.” Keep credentials in **Secure Project Access**.
- **Open editor** brings up the file tree and tabs. Search inside a file, select the relevant code and reference it in chat. Save manual changes before running a test.
- **Activity** shows what ran and where it failed. Use the terminal for build output and the browser for behavior. Check the Git diff before committing.

![Editor with project files and tabs](images/code-editor.png)

> Reproduce the chart overflow at 375 px. Find the component, fix only its layout and check the page again at 375 and 1280 px. Show the diff and report any remaining horizontal scroll.

**While the agent works** use Steer for a correction to the current task. Queue the next independent request. Pause the queue to edit or reorder pending messages. With the desktop running, pair Mobile Access on a trusted local network or use Cloud with Premium.

## 2. Build and test the hardware

| Toolchain | Project input | Target |
| --- | --- | --- |
| Arduino CLI | Folder containing the sketch | Fully qualified board name, for example `arduino:avr:uno` for the classic Uno |
| PlatformIO | Folder containing `platformio.ini` | Environment name from the project configuration |

Use the matching toolchain and install the board support it requires. Search the library registry first, then install the exact result in the right project. Compile before connecting an upload to a device.

> Read the PlatformIO environments and list the detected USB ports. Build the sensor environment if it exists. Report the first compiler error with its file and line. Stop before uploading.

When ready, match the physical board to its port. If multiple boards appear, select the intended device. Review the project, target and port in the confirmation dialog. A successful compile checks the build. Verify the actual sensor readings on the hardware after upload.

**Android companion app** — List connected Android devices, select one serial and approve installation of the workspace APK. Launch the exact package and inspect logs for its running process while reproducing the issue.

## 3. Prepare images and 3D assets

Use a configured image service for generation or masked edits. The service receives the selected image for editing. Choose a new PNG path and compare the result with the original. For a reusable 3D model, ask for named parts, materials and bevels. Keep the Blender source for revisions and the GLB for the scene.

> Model the enclosure with a matte body, removable lid and translucent LED. Name each piece. Save the GLB and Blender file. On the second pass, change only the lid material.

## 4. Compose music, effects and narration

| Audio | How it works | Example use |
| --- | --- | --- |
| Instrumental | Offline ambient or upbeat synthesis | A quiet bed under the demo |
| Effects | Offline chime, whoosh, paper or doorbell | A chime when the first reading arrives |
| Speech | A configured speech API with a selected voice | Narration timed to a product shot |

Export WAV or MP3. Offline presets run from 0.25 to 60 seconds. Listen to the individual files before mixing. Local dictation enters text into chat. Speech generation creates an audio file and sends the script to the selected service.

> Create 15 seconds of ambient music and a separate half-second chime. Save both as WAV. Leave the narration out until I approve the script.

## 5. Render a product video

Use Canvas, SVG or CSS for a 2D sequence. For a 3D shot, load the GLB into a Three.js scene and animate the camera and lighting. Supply local assets because the renderer has no network access. FFmpeg produces the MP4.

| Time | Picture | Sound |
| --- | --- | --- |
| 0–3 s | Fade in the product name | Start the music at low volume |
| 3–9 s | Rotate the enclosure to reveal the LED | Play the chime at the first reading |
| 9–15 s | Show the dashboard and hold the final number | Leave space for the closing line |

> Render this plan at 1080 × 1920 and 24 fps. Use the approved model and audio files. Keep the number readable for the final two seconds. Save a new MP4.

Motion renders support up to 60 seconds, 12–30 fps and up to eight audio tracks with independent start times and levels. Each frame dimension must be even and between 240 and 1920 pixels.

## 6. Edit an existing recording

Start with a six-frame PNG storyboard and optional timestamped transcription. Check the transcript against the recording before placing captions. Choose a trim range, title fades and original, normalized or muted sound. Save a separate MP4 and review its opening, caption timing and last frame.

> Review the screen recording. Find the first successful reading and propose a 20-second cut around it. Show the caption timings before rendering. Keep the source untouched.

## 7. Review and deliver

Use the workflow canvas for repeatable steps and a project skill for recurring instructions. For a web preview, check the production build locally and review the files intended for upload. Choose the connected destination, such as Vercel, Cloudflare Pages or Netlify. Confirm the deployment status and open the preview URL before requesting production publication. Keep the firmware upload and website deployment as separate decisions.

![Workflow canvas](images/workflows.png)

[More screenshots](SCREENSHOTS.md) · [Troubleshooting](troubleshooting.md) · [Back to Devura](../README.md)
