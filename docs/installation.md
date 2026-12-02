# Install Devura

## Choose a package

| System | Processor | Packages |
| --- | --- | --- |
| Windows 10/11 | x64 | Installer or complete no-install ZIP |
| macOS 13.5+ | Intel x64 or Apple Silicon ARM64 | DMG or application ZIP |
| Linux | x64 or ARM64, glibc 2.35+ | AppImage, deb, rpm or tar.gz |

Get files from the [official GitHub releases](https://github.com/parsico/devura/releases). Compare SHA-256 hashes with `SHA256SUMS.txt` attached to that release. Do not mix files from different architectures or versions.

Windows ZIP: extract the entire archive into its own folder and run `Devura.exe`. Keep all accompanying files. The Windows installer is not Authenticode signed.

macOS: open the DMG and drag Devura to Applications. The bundled coding runtime requires macOS 13.5+; the native computer-control helper in this release requires macOS 15+. Packages are ad-hoc signed and are not Apple notarized. Review macOS Privacy & Security if opening is blocked. Microphone permission is required for dictation; Screen Recording and Accessibility permissions are required for native computer control.

Linux: install deb/rpm through your package manager, or mark the AppImage executable and launch it. AppImage may require FUSE support. The tar.gz includes the complete unpacked application. Native desktop input is not included on Linux.

Native Windows ARM64 packages are not included because packaged Agent validation has not passed. 32-bit processors are not supported. Account and provider availability can differ by operating system and architecture.
