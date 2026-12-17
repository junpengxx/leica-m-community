<p align="center"><a href="../../03-指南与自查/常见报错自查.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/errores-comunes.md">🇪🇸 Español</a></p>

# M9 family common errors: first checks

> Model：跨机型 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: SD card error, shutter error, freeze, corrupt files, battery

> **Applies to: M9 / M9-P / M-E / M Monochrom (CCD version).** The card → battery → restart order and the error-message table apply to all four. Differences: the firmware version numbers at the end (1.174 / 1.176 / 1.196 etc.) belong only to the firmware shared by the M9 / M9-P / M-E — the M Monochrom runs different firmware with different version numbers, do not flash by these numbers; the M-E has no USB port, so USB-related checks do not apply to it.

**In short: swap card, swap battery, restart — most "faults" are card or power, not a dead body.**

## General rule: keep the order

The M9 is no longer young. Work through "card → power → restart → body" in
that order, change one thing at a time, and note the exact error message and
when it appears (at switch-on, during bursts, while writing, at low
battery). Those notes are worth far more than "it's broken" if it does need
repair. Do not reflash firmware at the first error, and do not open the body.

## SD card errors / card not recognised / slow writes

1. Card must be SD/SDHC, ≤ 32 GB; SDXC (64 GB+) is not supported — see
   [SD cards](sd-cards.md). If capacity is right and it still
   errors, continue below. Note that very new fast cards (e.g. UHS-II) of
   the right capacity are also on record causing errors and even a
   "shutter fault" message — rule that out with a plain SDHC card first.
2. Check the card's write-protect switch is not locked, and that the card is
   fully inserted the right way round (the manual's troubleshooting table
   starts with card insertion).
3. Try a known-good card; if that works, the card was the problem. Do not
   shoot anything important on the bad card again.
4. Format **in camera** (MENU → Format SD card), not only on a computer;
   back up photos first — formatting erases the whole card.
5. Dirty contacts: power off, remove the card, wipe its contacts with a dry
   cloth, reinsert. Do not blow into the slot or poke anything into it.
6. Slow writes or stalls after a few burst frames: suspect a slow/old card
   first, then battery level — write failures at low battery look exactly
   like a dying card (community experience).
7. A card that will not format even in camera is effectively dead. The
   manual says to ask your dealer/Leica service; in practice, replace the
   card instead of reformatting repeatedly and hoping.

## Shutter error / no response

1. Check charge; try a fully charged battery.
2. Confirm the baseplate is fitted and a card is inserted and not full:
   with card and buffer both full the camera cannot shoot, and that is not
   a shutter fault (the manual's table covers this).
3. Remove the lens and look at the shutter curtains — complete, no debris
   (look only; don't touch or blow). Creased, torn, or obstructed curtains
   mean straight to repair; do not test-fire.
4. Try another card: a stuck write makes the camera look dead.
5. If it repeats with a good card and battery: note the exact message and
   send it in. Do not keep forcing the release; each forced attempt can
   worsen curtain or cocking-mechanism damage.

## Freezes / stuck screen

1. Switch off, wait a few seconds, switch on.
2. Still stuck: remove the battery, refit it and power on (the manual's
   method for electromagnetic-field malfunctions; the manual specifies no
   waiting time — waiting some tens of seconds is community habit).
3. A blinking red LED means writing — let it finish before pulling the
   battery; only pull it if nothing happens for a long while. Cutting power
   mid-write is a common cause of corrupt files.
4. Frequent freezes: suspect the card first — swap it, format in camera,
   then observe (community experience). Next suspect the battery: an old
   battery can show a healthy charge yet sag under load, interrupting writes
   and freezing the camera. Compare with a fresh, fully charged battery.
5. Switches itself off immediately after switching on: the manual says
   check battery charge and watch for condensation — after coming in from
   the cold, let condensation clear before powering on; do not test it damp.

## Battery issues: won't power on, erratic gauge, date resets

1. Won't power on: check the battery is inserted correctly, charged, and
   the baseplate fitted (the manual's three checks). Then cross-test with a
   known full battery and a different charger to separate battery, charger,
   and body faults — see [battery and charger](battery-charger.md).
2. Swollen, hot, or leaking battery: stop using it at once. Do not charge
   it or put it back in the camera. Recycle it per local rules, not in
   household waste.
3. Fast drain or a jumping gauge: common with aged batteries of high
   internal resistance, especially during bursts, card writes, and cold
   weather. Verify with a new battery before concluding the body leaks power.
4. Date/time reset after long storage: per the manual, after about three
   months unused the internal backup charge that keeps the clock runs
   down; fit a fully charged battery and reset
   date and time. Not a fault. But if it resets at every battery change and
   quickly, record it and mention it at repair (to be verified).
5. Third-party batteries work, but gauge accuracy and cold performance may
   be off (community experience). For fault-finding, always use a genuine,
   fully charged battery as the reference to avoid false conclusions.

## Corrupt files / photos won't open

1. Don't format that card; shoot on another and keep the bad one for data
   recovery. Writing new photos to it overwrites recoverable old files.
2. Try a different card reader, and a different computer, to rule those out.
3. One or two bad frames usually mean an interrupted write (switched off,
   card pulled, or battery died early); a whole bad card means the card is
   worn out. Different causes, different fixes: habit for the first,
   a new card for the second.
4. For recovery, image the whole card first and recover from the image, not
   the original card. Recovery software guarantees nothing; important
   photos depend on the double backup you made beforehand.
5. Habit: wait for the red LED to go out before switching off or removing
   the card; back up important photos twice; format in camera before a new
   round of shooting.

## Message quick reference

| Message | Meaning | First move |
|---|---|---|
| `Sd` / `Attention No memory card` | No card inserted (manual) | Insert card, check orientation |
| `Full` | Card full (manual) | Swap card or delete photos |
| `Attention Bottom cover removed` | Baseplate not fitted (manual) | Fit the baseplate |
| `Attention Battery too low for sensor cleaning` | Charge too low for sensor cleaning (manual; needs ≥60%) | Charge the battery |
| `Attention Shutter Fault` | Shutter fault message (community record; not in the manual) | Swap card and fit a full battery first; if it repeats, send it in — do not force the release |

## When to send it in

Stop troubleshooting yourself if any of these apply:

- Good card, good battery, and restart all fail, or the same error returns.
- Visible shutter-curtain damage or debris, or a clearly abnormal shutter
  sound (hesitating, dragging).
- Body overheating, swollen battery, or any unusual smell: power off, stop
  using it, then contact a repairer.
- Errors accompanied by image defects (whole bad lines, large colour
  blocks) that persist with a good card and battery.

Before sending it in, prepare: a photo of the error screen, the exact
message and when it occurs, the body serial number, and the steps you have
already tried. Don't open the body yourself; once opened, the original
fault is much harder for a repairer to judge.

## Notes

- Change one thing at a time. Swapping card and battery together may fix it
  without telling you which was guilty — and the bad one will sabotage the
  next shoot.
- Firmware is not a cure-all. M9 firmware 1.174 / 1.176 / 1.196 each fixed card
  compatibility issues, but finish the checks above first; if you do update,
  follow [firmware update](firmware-update.md) on a fully
  charged battery, never at low charge or while the camera is faulting.
- At a used-body inspection, if an error appears, have the seller swap card
  and battery and demonstrate normal operation on the spot before discussing
  price. "It'll be fine after a format at home" is not a demonstration.

## Common misconceptions

- "A freeze means a dead main board": most freezes are card or battery and
  vanish after a swap.
- "The card reads fine on my computer, so the camera is at fault":
  computers and cameras demand different things of a card. A card that still
  errors after in-camera formatting should be retired.
- "Pulling the battery fixes everything": pulling it mid-write corrupts
  files, and needing to pull it repeatedly means the cause is still unfound.
- "The exact message doesn't matter": it, and when it appears, are what a
  repairer diagnoses from. "It showed an error once" says nothing.

## Sources

- M9 manual troubleshooting points (won't power on, cannot shoot, condensation, date reset, etc.): https://leica.manymanuals.com/film-cameras/m9/instruction-manual-19977
- Leica Wiki, M9 specifications and card-compatibility/firmware records: https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=M9&direction=prev&oldid=31141
- GetDPI forum, community experience on low battery causing interrupted writes and freezes: https://www.getdpi.com/forum/index.php?threads/major-frustration.27879/
