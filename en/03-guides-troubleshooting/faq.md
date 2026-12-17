<p align="center"><a href="../../03-指南与自查/常见问题.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/preguntas-frecuentes.md">🇪🇸 Español</a></p>

# 08 · M9 frequently asked questions

> Model： M9 family ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: FAQ, common questions, latest firmware, SDXC, corrosion

The questions newcomers ask most, a few sentences each, with details
linked to this repository's own guides. "Community experience" marks
long-standing user findings, not Leica's official position; "to verify"
marks claims this repository has not confirmed — do not treat them as
settled.

## Firmware

**What is the latest firmware?**
Fact: 1.216 (2017-11-29), for the M9 / M9-P / M-E; there is no newer
official release. Downloads and the M9 firmware versions:
[01-firmware](../01-firmware/official-firmware.md).

**Where do I download firmware?**
Fact: checked on 2026-12-11, Leica's official downloads area still offers
1.202 / 1.210 / 1.216; prefer the official site. Links are in
[01-firmware](../01-firmware/official-firmware.md) and [07-links](../05-links/README.md).

**How do I update?**
Follow the [firmware update steps](firmware-update.md); it
takes about 3 minutes: full battery, firmware file in the SD card's root
folder, switch on, wait for the prompt and confirm the version. Fact:
settings return to defaults afterwards (folder, file numbering and user
profiles all reset); do not switch off or remove the battery mid-update.

**Can I downgrade to older firmware?**
To verify: Leica's official update instructions only describe updating
and do not promise downgrading. There are community reports of flashing
back, but whether that is safe on every body is unconfirmed here; without
a clear reason, do not downgrade — first check tested reports for your
exact model on the forums.

**What is the 1.204 mentioned on forums?**
Community account: 1.204 was installed by repair points when CCD sensors
were replaced; it was never a public download and is not officially
confirmed. It cannot tell you whether a sensor was replaced — see the
corrosion section below and [01-firmware](../01-firmware/official-firmware.md).

**Is there modified firmware for straight-out-of-camera film colour?**
Yes — see [02-community-firmware](../01-firmware/README.md):
film-look firmware by community authors, introduced here with links to
the authors' own repositories. Flashing carries risk; prepare the
official firmware first and confirm the author's supported models and
rollback method before flashing.

## Corrosion (CCD delamination)

**What is the corrosion problem?**
Fact: on the M9 / M9-P / M-E / M Monochrom (CCD version), the coating on
the sensor cover glass can corrode, leaving small spots with white halos
in photos, most visible at small apertures. Leica acknowledged it
publicly in late 2014 and announced an improved sensor in mid-2015;
service replacements then switched over to the improved version. Details: [CCD corrosion check](ccd-corrosion.md).

**How do I check for corrosion?**
At the lowest ISO and a small aperture (f/16 or f/22), photograph the sky
or a light wall out of focus and look enlarged at 100% on a computer for
spots with a white-edged halo; dark specks are usually dust and vanish
after cleaning, corrosion spots remain. Steps:
[CCD corrosion check](ccd-corrosion.md).

**Can the firmware version prove the sensor was replaced?**
No. Use the CCD ID (community rule of thumb: ≥15 is the improved
version) + the seller's replacement documentation + your own sky test;
all three together are what count. The CCD ID is in the hidden menu —
see [how to check the shutter count](shutter-count.md).

**What if I find corrosion?**
Fact: Leica's official repair page states this CCD is discontinued,
defective sensors can no longer be replaced, a trade-in offer applies
instead, and other repairs are still accepted for now (read 2026-12-11).
Contact Leica customer care first to confirm current policy — entry
points are in [07-links](../05-links/README.md). Independent cover-glass
replacement is the other route; ask what glass is fitted, whether
calibration is included, and how long the warranty is.

**Can I clean the sensor on a corroded body?**
Community experience: no wet cleaning, no hard wiping, no sticky dust
tools — more of the corroded coating may come off; a blower for loose
dust only. The normal cleaning order is in
[sensor cleaning](sensor-cleaning.md).

## Cards, battery and everyday use

**Can I use a 64 GB card?**
No. Fact: only SD (≤2 GB) and SDHC (≤32 GB) are supported; SDXC is not
recognised. See [choosing an SD card](sd-cards.md).

**Card not recognised, slow writing, camera frozen — what first?**
Try a known-good card, a fully charged battery, and a restart; most
"faults" are card and power problems. Format the card in the camera, and
do not switch off or remove the card while the red write light is on.
Step-by-step checks: [common errors](common-errors.md).

**Which battery should I buy?**
Fact: BP-SCL1 (14464), charger 14470; the BP-SCL2 is for the M240 —
don't buy it. Community experience: used genuine batteries are often
years-old stock with faded capacity; ask about production year and
returns first. See [battery and charger](battery-charger.md).

**Where is the shutter count?**
Not in the normal menu: NumExposures, under Body Debug Data in the
hidden menu. Look at the number and switch off; do not change the
calibration items in that menu. Key sequence:
[how to check the shutter count](shutter-count.md).

**How do I date a body or lens by its serial number?**
Body and lens numbers are separate systems; the result is the batch
allocation year, about ±1 year, not an exact production date. Sites are
collected in [serial-number lookup](serial-number-lookup.md);
a number cannot prove authenticity, originality or no past repairs —
still work through the
[used-buying checklist](used-buying-checklist.md).

## Image quality, bad pixels and the rangefinder

**What about hot pixels, red dots or vertical lines in photos?**
First tell corrosion apart from dead pixels/bad lines: fixed-position
red/white dots, worse at high ISO, sometimes streaking into a vertical
line, point to bad pixels/lines. Tools come in two kinds — post-processing
repair and in-camera masking — with different risk levels; see
[03-repair-tools](../02-tools-repair/README.md) and the
[CCD corrosion check](ccd-corrosion.md).

**What if the rangefinder patch is misaligned?**
First use the [rangefinder check](rangefinder-check.md)
to tell infinity error, near-distance error and vertical misalignment
apart, and swap lenses to rule the lens out. In most cases send it in for
calibration rather than turning screws first.

**A white wall goes red on one side and cyan on the other — is it broken?**
Probably not. Fact and community experience: with wide angles of 28mm
and below, edge light arrives at a steep angle and the body corrects by
lens model, so this colour shading (red edge) is common; wrong lens
detection makes it worse — fix detection first, and if it persists with
the right setting it may be inherent to that lens design, leaving
post-processing. See
[red edge](red-edge.md) and
[lens detection and 6-bit coding](lens-detection-6bit.md).

**What should I know about DNG post-processing?**
Fact: the M9 shoots DNG (compressed or uncompressed) and JPEG; DNG keeps
far more room to fix exposure and colour than JPEG. Community experience:
shoot DNG+JPEG for important work — JPEG to judge the straight-out look,
DNG as the master file — and keep ISO as low as you can, as high-ISO
noise builds up fast. Colour-style tools are in
[06-research](../all-projects.md).

**How high can ISO go?**
Fact: the specified range is ISO 80–2500, with 160 the lowest regular
value (80 is a pull-down). Community experience: 160–640 is the safe
zone, noise rises clearly from 800 up, and at night opening the aperture
beats raising ISO; how much noise you accept is personal.

## Model differences and choosing a lens

**M9, M9-P or M-E — which one?**
Fact: all three share the same sensor, image quality and firmware, and
the same corrosion risk; they differ in looks, materials and small
features such as the frame-preview lever and USB port. Choose by
condition, sensor state and price rather than paying much extra for the
badge; comparison table in [M9 / M9-P / M-E](m9-m9p-me.md).

**How does the M9 differ from the M8 and M10?**
Fact: the M8 is a 10.3 MP APS-H (about 1.33× crop) CCD camera — lens
angles of view must be multiplied, and colour work usually needs an
external UV/IR filter; the M9
is an 18 MP full-frame CCD and needs no UV/IR filter. The M10 is a 24 MP
full-frame CMOS camera with live view, far better high ISO and screen,
but no CCD sensor. The choice is full-frame CCD character versus modern
performance.

**What focal length for a first lens?**
Community experience: 35mm or 50mm is the safest start, matching the two
most-used frame-line pairs in the finder (28/90, 35/135, 50/75) and
keeping manual focus easy to learn. Wide angles of 28mm and below need
the right lens-detection setting to avoid colour shading, and 90mm and
longer means small frame lines and harder focusing — avoid both at first.
Coding and detection settings:
[lens detection and 6-bit coding](lens-detection-6bit.md).

**Do old and third-party lenses work?**
Most fit, with exceptions: the manual lists the Hologon 15mm f/8, the
Summicron 50mm f/2 with close-up setting, and the 1954–1968 retractable
Elmar 90mm f/4 as unusable, and retractable lenses must never be
collapsed into the body (the current Macro-Elmar-M 90mm f/4 excepted).
Without 6-bit coding, select the matching model manually in the menu — the wrong wide-angle model gets vignetting
and colour shading wrong together. For third-party wide angles, try the
closest original model in focal length and design (community experience).
Do not put an M8 UV/IR filter on an M9; it can cause colour casts.

**Does it have autofocus and live view?**
No. Fact: the M9 is a manual-focus rangefinder — focus with the patch,
compose with frame lines, no live view and no video. Decide before
buying whether that way of shooting suits you; buying checks are in the
[used-buying checklist](used-buying-checklist.md).

## Repair channels

**Where do I get it repaired?**
Ask Leica customer care first: the official page says non-sensor repairs
are still accepted for now, and corroded bodies go through the trade-in
policy; official entry points and independent-repairer directories are
in [07-links](../05-links/README.md). This repository does not recommend
specific shops; before sending a camera in, confirm parts, calibration,
warranty, total price and turnaround.

**What matters most when buying used?**
Three things set the price: CCD corrosion, shutter count and rangefinder
focus; then work through the rest (bad pixels/lines, finder, metering,
baseplate, card slot, and so on). Full list:
[used-buying checklist](used-buying-checklist.md).
