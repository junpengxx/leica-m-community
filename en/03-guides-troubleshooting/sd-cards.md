<p align="center"><a href="../../03-指南与自查/SD卡怎么选.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/tarjetas-sd.md">🇪🇸 Español</a></p>

# Choosing an SD card for the M9 family

> Model：跨机型 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: SD card, SDHC, SDXC, 32GB, SanDisk, photos won't save

> **Applies to: M9 / M9-P / M-E / M Monochrom (CCD version).** All four share the same slot spec: SD up to 2 GB, SDHC up to 32 GB, SDXC unsupported on all of them. Differences: the version numbers in "Compatibility and firmware" (1.174–1.216) belong only to the firmware shared by the M9 / M9-P / M-E — the M Monochrom runs different firmware; the shots-per-card table is estimated from the colour models' file sizes, so for the M Monochrom go by your actual file sizes.

**In short: buy only SD or SDHC, 32 GB maximum; do not buy SDXC
(64 GB and up) — unsupported, and usually not recognised. 8–16 GB is the most
practical size; carry several cards.**

## Background

The M9 has a single card slot and no in-camera backup, so both the
card you choose and your habits matter. It is a 2009 camera and its
slot stops at SDHC: SD up to 2 GB, SDHC up to 32 GB. SDXC (64 GB and
up) is not officially supported; the camera usually will not recognise
it or will error (isolated forum reports of FAT32-reformatted SDXC
working are unverified, to be checked).

## Capacity: how many photos per card

M9 file sizes (official technical data): compressed DNG about 18 MB,
uncompressed DNG about 36 MB, JPEG about 2–10 MB. Rough counts
(actual numbers vary with subject matter):

| Card size | Compressed DNG | Uncompressed DNG |
| --- | --- | --- |
| 4 GB | ~220 | ~110 |
| 8 GB | ~440 | ~220 |
| 16 GB | ~880 | ~440 |
| 32 GB | ~1770 | ~880 |

8 GB or 16 GB is what the community commonly uses: enough for a full
day, without putting months of photos on one card that could be lost.
32 GB works too, just slightly slower to format and review (community
experience). Old 2 GB SD cards are too small for shooting, but fine as
a dedicated firmware-update card.

## Speed: a fast card does not help much

The bottleneck is the camera itself: processing one DNG takes a few
seconds, the official specification is about 2 frames/s for at least
8 frames in sequence (actual count varies with format), and the red write light
staying on for a few seconds is normal. Tests back in 2009 already
found that a faster card barely changes in-camera write times — a fast
card mainly speeds up copying to the computer. So:

- No need for top-tier fast cards for the M9; a mid-speed name-brand
  SDHC is enough.
- New SDHC cards today are usually UHS-I; in the M9 they run at the
  camera's speed and generally work, but individual cards can still
  misbehave (see the historical note below). Test before an important
  shoot.
- Signs a card is too slow or failing: the red light stays on very
  long after a burst, or photo review lags badly. Rule out age and
  dirty contacts before blaming speed.

## Compatibility and firmware version

Newer firmware means better card compatibility: 1.174, 1.176 and
1.196 all worked on it. If a card misbehaves, first make sure the
firmware is at [1.216](firmware-update.md) before judging the card.

Historical note: in 2011 Leica explicitly did not recommend the
SanDisk Extreme Pro SDHC I UHS-I and Extreme HD Video SDHC I
(anomalies in testing at the time); from 1.176 onwards SanDisk cards
went through compatibility testing. Old or very fast cards can still
misbehave individually — test one before an important shoot. This was
a conclusion about cards of that era; it does not guarantee that a new
card with the same name today is either good or bad.

This site does not maintain a "compatible cards list": batches and
controllers under the same product name change over time, so such
lists go stale quickly. Buy name-brand SDHC from a reputable seller
and test it when it arrives.

## Formatting and everyday habits

- **Format the card in the camera**, not on the computer. A card used
  in another camera should be formatted in the M9 before shooting.
- While the card is being written (red light on), don't power off,
  don't open the baseplate and pull the card, and don't review photos;
  wait for the light to go out (community experience, especially
  important on early firmware).
- Copy and back up the day's photos, then format the card; do not let
  one card accumulate months of photos.
- Several small cards in rotation are safer than one big card; when
  travelling, keep full cards separate from the camera.
- Avoid deleting photos one by one in the camera; cull on the computer
  and clear the card by formatting (community habit).

## Signs a card is failing

Stop using the card and copy off whatever you can if you see any of:

- The camera reports a card error, says the card is full when it is
  not, or does not recognise it;
- Photos are missing, corrupted, striped or unopenable on review;
- Write times suddenly get much longer, or the red light stays on;
- The computer errors while reading, or copying fails halfway;
- The card body is cracked, contacts are oxidised, or the write-protect
  switch is loose.

If the data matters, scan the card read-only with recovery software
first; do not write anything more to it and do not format it first.
After recovery, retire the card — do not trust it with anything
important again.

## Notes

- Reformatting an SDXC card on a computer does not make it supported;
  do not gamble an important shoot on it.
- Buy from reputable sellers: counterfeit cards with fake capacity and
  speed are a common cause of "photos won't save".
- The card used for a firmware update must also meet the limits above
  (see [M9 / M Monochrom firmware update steps](firmware-update.md)).

## Common misconceptions

- "Bigger is better" — the M9 tops out at 32 GB, and losing one big
  card loses more.
- "A faster card means faster bursts" — the bottleneck is camera
  processing; fast cards mainly help when copying to a computer.
- "Formatting on the computer is faster" — it is, but file-system
  details may not match what the camera expects; format in the camera.
- "SanDisk cards never work in the M9" — that was a 2011 note about
  two specific models; compatibility testing followed in 1.176. Test
  a new card when you get it.

## Sources

- M9 official technical data (slot limits, file sizes, continuous
  shooting): Leica PDF
  https://leica-camera.com/sites/default/files/pm-29341-Leica-M-9--M-9-P_Technical-Data_en.pdf
  and via Leica Wiki:
  https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=M9&diff=cur&oldid=6992
- 1.174 / 1.176 / 1.196 firmware notes (SD compatibility, SanDisk
  note): same Leica Wiki M9 entry; 1.196 also at
  https://blog.bergencountycamera.com/2012/08/leica-m9-firmware-v-1-196/
- 2009 SD card speed test (M9 write bottleneck is camera processing):
  https://www.kenrockwell.com/tech/sd-speed-test-2009-10.htm
- M9 specification summary (file sizes, slot limits):
  https://www.capstan.at/Photography/R_Leicam9.html
- M Monochrom manual, technical data (SD up to 2 GB, SDHC up to 32 GB): https://www.libble.eu/leica-m-monochrom/online-manual-692089/?page=0166
