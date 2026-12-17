<p align="center"><a href="../../03-指南与自查/固件升级步骤.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/actualizar-firmware.md">🇪🇸 Español</a></p>

# M9 / M Monochrom firmware update steps

> Model： M9 / M Monochrom ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | [Firmware downloads](../01-firmware/official-firmware.md)
Keywords: firmware update, flashing, upd, 1.216

**In short: almost everyone should just update to the latest official
version, 1.216. Fully charged battery + card formatted in the camera +
.upd file in the root directory + switch on and confirm the prompt.
About 3 minutes total, and never cut the power midway.**

## Background

Firmware is the camera's internal software: it controls the menus, lens
detection, SD card compatibility and so on. The M9, M9-P and M-E share
the same firmware; the latest official version is **1.216** (released
2017-11-29). The M Monochrom uses different firmware (latest 1.022) —
the files are not interchangeable, so check the model when downloading.

To see your current version: press **MENU** and scroll down to
**Firmware**; the version shown is what is installed.

## Which version to install

Main changes in recent versions (official release notes):

| Version | Main changes |
| --- | --- |
| 1.174 / 1.176 / 1.196 | Successive SD card compatibility fixes (see [Choosing an SD card for the M9 family](sd-cards.md)); 1.196 also improved power management, switching the camera off automatically if an old battery is unstable |
| 1.202 | Lens detection for the Summarit-M 35/50/75/90mm f/2.4 |
| 1.210 | Lens detection for the Summaron-M 28mm f/5.6 |
| 1.216 | Lens detection for the Thambar-M 90mm f/2.2 and Noctilux-M 75mm f/1.25 ASPH. |

In other words, versions after 1.196 mainly add detection data for new
lenses; there is no big change in image quality or features. Community
experience is that you can jump straight to 1.216 without stepping
through versions (Leica does not spell out cumulative behaviour);
unless you have a specific reason, go straight to the latest.

One thing you may see mentioned in the community: bodies that received
the newer replacement sensor were sometimes returned by Leica service
with a 1.204 firmware that was never offered for download (several
forum reports, not officially confirmed, to be verified). Seeing
1.204 is not a problem, and updating to 1.216 does not affect the
sensor (community experience).

## Before you start

- **A fully charged battery** (see [M9 family battery and charger](battery-charger.md)).
  Leica's instructions only say the camera shows a warning if charge is
  insufficient (no threshold is published); if you see that warning, stop
  and charge fully first. Old batteries can misreport their charge.
- An SD/SDHC card (32 GB maximum, see [Choosing an SD card for the M9 family](sd-cards.md)).
  Copy off any important photos first — the card gets formatted in the
  camera before the update.
- A card reader and a computer.
- The firmware file: after unzipping, the file ending in **.upd**.
- Note down settings you have changed (see "Settings are reset" below).

## Steps

1. Format the memory card in the camera.
2. Power off, take the card out, and put it in the computer's card reader.
3. Copy the firmware file (.upd) to the **outermost level** (root
   directory) of the card; do not put it in a folder, and do not rename it.
4. Eject the card safely, put it back in the camera, and close the baseplate.
5. Simply switch the power on and wait at least 3 seconds; the update
   prompt appears on screen (no button needs to be held; Leica's English
   instructions only require waiting at least 3 seconds after switch-on).
6. The screen asks whether to update and shows the version it will
   install. **Check that the version is the one you want**, then confirm.
7. Wait about 180 seconds (Leica's figure; it may finish sooner),
   touching nothing: do not power off, do not
   remove the battery, do not open the baseplate, do not remove the lens.
8. When prompted to restart, power off and on again. Done.

## After updating: settings are reset

So write down (or photograph) your usual settings beforehand, then set
them again afterwards. Leica states the camera returns to default
settings, including folder, file numbers and user profiles (profiles
are deleted). Common ones to redo: file format (DNG/JPEG), ISO, lens
detection, auto power-off time, language, user profiles; after the file
numbering resets, take care not to overwrite older photos with the
same names.
Finally check the version under MENU → Firmware and take a test photo.
Formatting the update card once more in the camera, to remove the .upd
file so it cannot trigger an update by accident later, is a good habit
(community practice).

## Can you downgrade (roll back)?

Leica has never published a downgrade procedure or stated that
downgrading is supported (to be verified). Individual owners report
successfully installing an older .upd with the same steps (single
reports, to be verified), but this is
not officially guaranteed and an individual body might refuse or
misbehave. There is rarely a reason to: versions after 1.196 differ
only in lens detection data, so going back gains nothing. Unless you
have a specific reason (for example keeping 1.204 as evidence of a
replacement sensor when selling), leave it alone.

## Bricking risk and power safety

Updating rewrites the camera's internal software. Leica's instructions
warn explicitly that switching off, removing the card or removing the
lens during the update can seriously damage the camera — in the worst
case it needs service. So:

- Only update on a fully charged battery; do not gamble on a nearly
  empty one.
- Put the camera on a table and do not carry it around during the
  update, so the switch cannot be knocked.
- No change on screen during the 180 seconds does not mean it is
  stuck; wait patiently for the restart prompt.
- If power really was cut and the camera will not switch on: try once
  with a fully charged battery. If it still does not respond, stop
  retrying and contact Leica service or a reputable repair shop,
  explaining what happened.

## Notes

- The .upd must sit in the card's root directory. Inside DCIM or any
  other folder the camera will not find it, and no update prompt will
  appear at power-on.
- Only use firmware from a trustworthy source (Leica's download page,
  or the verified files in [Firmware downloads](../01-firmware/official-firmware.md)
  here). Do not use renamed files of unknown origin.
- M9/M9-P/M-E and M Monochrom firmware are not interchangeable.
  Whether the camera rejects a file for the wrong model is not stated
  by Leica (to be verified) — do not test it.

## Common misconceptions

- "You must update one version at a time" — no; community experience
  is that you can jump straight to 1.216 from an old version.
- "Updating improves image quality" — after 1.196 it is mainly lens
  detection data; image quality does not change. Firmware fixes
  compatibility and recognition problems.
- "Updating deletes my photos" — only photos left on the card you
  format; copy them off first. The camera itself stores no photos.
- "No update prompt at power-on, so the camera is broken" — first check
  the .upd is in the root directory, the file name is unchanged, and
  the card was formatted in the camera.

## Sources

- Leica's official firmware update instructions for M8/M9/M Monochrom/M-E
  (Chinese/English PDF):
  https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM%20_ME_Chi.pdf
- Leica download page (1.202 / 1.210 / 1.216 and release notes):
  https://leica-camera.com/en-US/downloads?download_area_category=1161&download_area_subcategory=1115&field_media_document_language=984&page=1
- Official 1.216 release notes (Thambar-M 90, Noctilux-M 75 detection):
  https://leica-camera.com/sites/default/files/Improvments%20Firmware%20Updates%201_216_1022_en.pdf
- 1.196 changes (SD compatibility, power management, battery advice):
  https://blog.bergencountycamera.com/2012/08/leica-m9-firmware-v-1-196/
- Leica Wiki (L-Camera-Forum) M9 entry, firmware history and SD notes:
  https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=M9&diff=cur&oldid=6992
