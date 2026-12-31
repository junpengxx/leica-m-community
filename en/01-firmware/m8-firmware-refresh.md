<p align="center"><a href="../../01-固件/m8-firmware-refresh.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/m8-firmware-refresh.md">🇪🇸 Español</a></p>

# m8-firmware-refresh [M8 firmware]

> Model: M8 | Type: Firmware | Tags: community

[Back to research list](../all-projects.md) | [Back to home](../README.md)

**In short: Combines the two M8 firmware projects above into one update and adds arrow-key shortcuts — ISO, white-balance shift and A/B JPG look switching.**

| Item | Detail |
|---|---|
| Author | @WarsawYing |
| Original repo | [WarsawYing/m8-firmware-refresh](https://github.com/WarsawYing/m8-firmware-refresh) |
| Licence | Not stated in the original repo (the upstream code it integrates is MIT; see Credits there) |
| Camera | Leica M8, firmware 2.014 (described as the original M8; M8.2 support is not stated in the original repo) |
| Version | 1.4.1 Standard (released 2026-12-23; checked 2026-12-31) |

## Plain-English introduction

This is an integrated patch released in December 2026 (ver1 when checked 2026-12-11), with Chinese and English documentation. It puts gasdevmco's 14-bit DNG (a raw file recording far more tonal steps) and camera statistics together with lukebaze's Kodachrome 64 / Portra 160 film looks in a single update file, then redesigns the shooting controls: ISO and white balance used to live in menus; now the arrow keys and rear dial handle them directly.

The handiest new feature is A/B look switching: assign a JPG look to slot A and another to slot B (B starts as black & white), then press the right arrow while shooting to flip between them — colour on A, black & white on B, same scene, one press, no menus. White balance can also be shifted: blue–amber and green–magenta, four steps each way, effectively a fixed offset on top of auto white balance, handy against the M8's colour casts.

Functional boundaries: people who have already decided to flash 14-bit plus film looks and want everything in one package with faster controls. The trade-offs are a more involved build (below) and how new the project is — the extent of on-camera testing is not stated in the original repo.

## What it does

- UP / DOWN arrows raise or lower ISO one step immediately.
- Rear dial adjusts exposure compensation (first click opens the page, then ⅓ EV per click).
- LEFT opens the white-balance menu; RIGHT from the list opens the two-axis shift (blue–amber, green–magenta, four steps from centre each way); SET centres both axes.
- RIGHT switches between JPG looks A and B; INFO browses looks on the SD card and assigns them to A or B; RIGHT there opens camera statistics.
- Built-in looks: Adobe RGB = Kodachrome 64, ECI RGB = Portra 160, sRGB Low saturation = black & white.
- JPG fine+RAW saves a JPG alongside a 14-bit raw file (.RAW) for every shot.

Note: the arrow shortcuts work when the camera is awake and the rear screen is off; A/B switching and white-balance shift need sRGB / Standard saturation selected; chosen looks and shift values last only until power-off.

## How to use it, and cautions

You need: an M8 on firmware 2.014, your own official 2.014 file `m8-2_014.upd` (no Leica firmware is included), and a Mac. The build is more involved than the other projects: download and extract the ver1 source ZIP, then in a terminal create a Python 3.12 virtual environment, install dependencies, and have the Xcode command-line tools plus an ELF-capable `ld.lld` linker available (the repo gives the full macOS commands to copy; be ready to type in a terminal. Building on Windows or Linux is not described in the original repo). The build verifies your official file and produces the update plus a PROFILES folder of looks; copy both to the SD card root and follow Leica's normal update procedure.

Flashing risk and rollback (important):

- A new project (ver1, December 2026, checked 2026-12-11); how widely it has been tested on cameras is not stated in the original repo. Flash at your own risk.
- The original repo does not describe a rollback procedure. The prudent approach is the same as the other projects: before flashing, prepare a separate card holding only the stock `m8-2_014.upd` so you can flash back to stock; flash on a full battery and do not touch the switch, battery or card while it runs.
- The generated update has a published SHA-256 checksum — compare it before flashing to be sure the file is intact and the right one.

## Related projects

- [leica-m8-firmware 14-bit DNG patch](leica-m8-firmware.md): The upstream patch: source of 14-bit DNG and more
- [LeicaM8-mod film look](leicam8-mod.md): The upstream film look behind the combined patch’s A/B looks

## Support the author

If you find it useful, star the original repo: [WarsawYing/m8-firmware-refresh](https://github.com/WarsawYing/m8-firmware-refresh) (and the upstream authors @gasdevmco and @lukebaze)
