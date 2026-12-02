# Troubleshooting

## A visual answer appears as JSON

Use the latest version. Devura accepts validated `devura-ui` or JSON visual blocks, including single blocks and complete envelopes. Invalid or unsupported objects stay visible as text so their content is not silently lost.

## Tool details are large

Open the Activity card and navigate its text pages. Full tool results are loaded when opened. Copy the original result when you need to inspect it in an editor.

## Steer or queued tasks

Steer requires a supported, ready running agent and text-only input. A task targeting a different model or access policy stays queued for its own turn. Explicit manual queue pauses require Resume. Inspect failed tools before repeating consequential actions.

## Downloads or updates

Check available storage, network access and the matching processor architecture. Update downloads verify size and checksum. Keep the full application directory together when using a no-install build.

## Slow rendering or graphics freezes

In **Appearance**, enable **Graphics optimization** and restart Devura. This reduces effects and uses software rendering; compare performance on your device before keeping the setting. Include your graphics mode and whether you are using a virtual machine or remote desktop when reporting a freeze.

## Dictation

Check microphone access and the selected input device. Dictation is local; initial setup may need a verified model download. Click the microphone to start or stop listening, and Send to submit a message.

## Report a reproducible issue

Include Devura version, OS version, processor architecture, steps, expected behavior and a redacted screenshot or Activity excerpt. Never include API keys, passwords, session cookies or private project files.
