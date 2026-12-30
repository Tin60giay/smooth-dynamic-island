# Smooth Dynamic Island · Copyright and modification notice

**Modified 2026-12-30 by [Tin60giay](https://github.com/Tin60giay)** · Release `island-0.7.0-1` for Windows 11 x64.

## Authorship

- Original program **[Smooth](https://github.com/fursonek/smooth)** by [fursonek](https://github.com/fursonek) and the [Smooth contributors](https://github.com/fursonek/smooth/graphs/contributors). Copyright © 2026 Smooth contributors. Each contributor retains rights to their work. Original notices and Git history are preserved.
- Based on Smooth 0.7.0, commit [56b6bcc74ead21c4f1a7fa2fb39cb33ca199ed67](https://github.com/fursonek/smooth/commit/56b6bcc74ead21c4f1a7fa2fb39cb33ca199ed67). The original README is preserved as `README.upstream.md` in the source tree.
- Independent fork maintained by **Tin60giay**. The upstream authors receive credit for the Windows shell, taskbar, pill, media controls, Start, search ranking, language support, graphics and other existing features. The fork makes no claim of ownership of the original work or endorsement by its authors.

## Changes on 2026-12-30

- Separated the pill from the bottom bar and placed it at the top center by default. Adjusted the layout, panel anchoring, controls and settings. Added manual folding per display, a slim restore target without the glass shadow, and optional automatic hiding.
- Updated Start to search the displayed IME composition before confirmation. Kept app and file results in sync when the composition changes, ends or is cancelled. Added regression tests for Vietnamese input and layout.
- Directed release checks to this fork with separate update state, identified the fork in Windows file properties, and added Vietnamese documentation, a demo render and ZIP packaging. The source diff against the base commit documents the modified files.

## License and corresponding source

The complete modified program is distributed under **GNU General Public License version 3 only** (SPDX `GPL-3.0-only`). The full text is in [LICENSE](LICENSE). You may use, study, modify and redistribute the program under those terms. Preserve copyright, license and warranty notices, identify and date further changes, and make the corresponding source available under the GPL when distributing binaries as required by section 6.

**No warranty** · The program is provided without warranty, including implied warranties of merchantability or fitness for a particular purpose, to the extent permitted by law. See GPL sections 15–17.

- Release with binary and corresponding source at no extra charge — https://github.com/Tin60giay/smooth-dynamic-island/releases/tag/island-0.7.0-1
- Exact source ZIP — https://github.com/Tin60giay/smooth-dynamic-island/archive/refs/tags/island-0.7.0-1.zip
- Source tree and build scripts — https://github.com/Tin60giay/smooth-dynamic-island/tree/island-0.7.0-1

## Components and credits

- The original `smooth-motion`, `smooth-shapes` and `smooth-compose` crates retain their **MIT OR Apache-2.0** terms. Their license files are in each respective crate directory and in the release ZIP.
- The release ZIP includes `THIRD-PARTY.txt` with resolved package versions, sources and license identifiers, and `licenses/` with the dependency license texts and Rust library notices. See `Cargo.lock` in the source tree for exact dependency checksums.
- Weather data by [Open-Meteo](https://open-meteo.com/), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Windows is a trademark of Microsoft. Dynamic Island is a trademark of Apple Inc. This independent community project is unaffiliated with Microsoft or Apple. All other names and marks belong to their respective owners.

## Build

From the matching source tree on Windows 11 x64, install a stable Rust x64 toolchain (Rust 1.90 or newer) and its Windows build tools. With the standard MSVC toolchain use Visual Studio C++ Build Tools and a Windows SDK. The published ZIP used Rust 1.101.0 for `x86_64-pc-windows-gnu` with LLVM-MinGW 20261215 UCRT tools available on PATH. The workspace stores the program version as 0.7.0.

```powershell
$env:RUSTFLAGS = "--remap-path-prefix=$((Get-Location).Path)=/smooth"
cargo build --release --locked -p smooth-shell
.\target\release\smooth.exe --version
```

For a ZIP, install the Rust documentation component and Python 3. Set `LLVM_MINGW_ROOT` to the LLVM-MinGW directory if used. Generate the preview and package from the repository root.

```powershell
.\target\release\smooth.exe --render bar docs/images/dynamic-island.png screen=1080x235 open=pill-music-keys set=pill.progress=true vi
python tools/package-island.py
```

Output is written to `out/island-release`. Different toolchains may produce different binary hashes.
