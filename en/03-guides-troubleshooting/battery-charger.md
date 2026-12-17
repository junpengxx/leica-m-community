<p align="center"><a href="../../03-指南与自查/电池与充电器.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/bateria-cargador.md">🇪🇸 Español</a></p>

# M9 family battery and charger

> Model：跨机型 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: battery, BP-SCL1, 14464, charger, 14470, battery life

> **Applies to: M9 / M9-P / M-E / M Monochrom (CCD version)** (battery BP-SCL1 / 14464 and charger 14470 fit all four, and the M8 / M8.2 as well). Differences: the "firmware 1.196 improved power management" note belongs only to the firmware shared by the M9 / M9-P / M-E — the M Monochrom runs different firmware with no such version number; none of the four charges over USB, and the M-E has no USB port at all.

**In short: the battery is the BP-SCL1 (part 14464) and the charger
is the 14470. A full charge is officially about 350 shots — carry a
spare.**

## Background: get the models right

- Battery: **BP-SCL1, part number 14464**, lithium-ion, 3.7 V. Rated
  capacity varies by source/batch (M9 technical data says 1900 mAh;
  current original batteries are marked 1860 mAh) — go by model and
  part number, not the capacity figure. Fits the M8, M8.2, M9, M9-P,
  M-E and M Monochrom (CCD version, not Typ 246).
- Original charger: **BC-SCL1, part number 14470** (the compact charger
  supplied with the M9), for the same bodies. The older standard charger
  **14463** seen second-hand also charges this battery (the manual
  explicitly allows it); it is not the wrong charger.
- **Don't buy the wrong one: the BP-SCL2 is the M (Typ 240) battery
  and cannot be used in the M9.** M10 and M11 batteries do not fit either.
- The M9 cannot charge over USB; the battery comes out and goes in the
  charger.

## Reading the charger LEDs

Insert the battery contacts-down, arrow end first, pushed fully into
the slot (the shape prevents wrong insertion), then connect power.
From the manual:

| LED | Meaning |
| --- | --- |
| Green CHARGE LED flashing | Charging |
| Yellow 80% LED after about 2 hours | About 80% charged, roughly 280 shots — fine to use if in a hurry |
| Green LED steady after about 3.5 hours | Fully charged (100%), roughly 350 shots |

The charger does not overcharge. Unplug it before removing the battery.
The manual also notes the battery must be at 0–35 °C to charge, and
both LEDs flashing quickly (>2 Hz) means a charging error: disconnect,
check temperature, then retry.
The manual also notes that a new battery reaches full capacity only
after 2–3 full charge/discharge cycles, and that this full cycle
should be repeated every 25 cycles.

Inside the body there is a built-in backup battery that keeps the date
and settings (for about 3 months). Once the main battery is inserted,
the backup recovers full charge after about 60 hours (camera need not
be on). For long storage the manual says to remove the main battery;
the cost is that after about 3 months the backup is exhausted and
personal settings must be redone. Do not leave the main battery in the
camera unattended for a year (deep discharge).

## Battery life: official figures and community experience

- Official: about 350 shots on a full charge (CIPA standard, each
  shot reviewed for 4 s), about 280 at 80% (manual).
- Community experience: real numbers vary a lot. Tests with new
  batteries commonly reach about 400–500 shots (more with little screen
  use); aged batteries can fall well below the official 350. Frequent review on the rear screen and
  cold weather cut the count noticeably; turning off auto-review and
  rarely using the screen stretches it.
- Firmware 1.196 improved power management: the camera monitors
  battery stability internally and switches off automatically if an old
  battery is unstable. Leica's advice at the time was to replace M8/M9
  batteries after 3 years at the latest; if a battery suddenly gives
  far fewer shots after the update, it is due for replacement
  (official 1.196 notes).
- The charge indicator is an estimate. An old battery may show charge
  remaining and then shut down without warning — carry a spare for
  anything important.

## Original vs third-party batteries

- Original BP-SCL1: accurate charge readout, reliable contacts and
  build; downsides are price and the fact that much of the stock for
  sale is years old and may already have lost capacity.
- Third-party batteries: cheaper and often freshly made, but quality
  varies — capacity may be overstated, the charge readout may be
  wrong (for example showing full until it suddenly dies), and poorly
  made ones can fit stiffly.
- Either way, ask about the year of manufacture and the return policy
  before buying, and test a new battery through a full cycle or two,
  counting real shots, before deciding to keep it (practical advice,
  not an official conclusion).
- Stop using any battery that is swollen, unusually hot, smells odd or
  has a damaged shell: do not charge it and do not fly with it.

## Storage

- For long storage, leave the battery around half charged (not full,
  not empty) in a cool, dry place, and check and top it up every few
  months (general lithium-battery practice).
- Do not leave a battery in the camera unattended for months, and keep
  batteries out of hot cars, away from radiators and direct sun.
- Keep contacts clean and dry. Carry spares in a battery case or
  insulated pouch, not loose with keys and coins.

## Travelling

- Under general airline rules **spare (uninstalled) lithium batteries
  travel in the cabin only, never in checked baggage**, with protected
  terminals (case or tape); whether a battery installed in the camera
  may be checked depends on the airline. Check your airline's and
  airport's current rules before departure.
- The 14470 charger is multi-voltage; you just need the right plug
  adapter. When buying a used charger, check which mains lead it
  comes with.
- In cold weather keep the spare battery in an inside pocket; a warm
  battery lasts longer (community experience).

## Notes

- Charge fully before a [firmware update](firmware-update.md) or a
  long shoot; the camera warns on low charge (Leica publishes no
  threshold) — if the warning appears, do not proceed.
- Sensor cleaning mode needs at least 60% charge (see
  [M9 family sensor cleaning](sensor-cleaning.md)).
- Slight warmth during charging is normal. If battery or charger is
  too hot to hold, smells, or the battery swells, unplug and stop
  using it.

## Common misconceptions

- "The BP-SCL2 has more capacity, can I make it fit?" — no. Different
  battery; the M9 takes only the BP-SCL1 (14464).
- "Yellow LED means full" — yellow is 80%; full is the green LED
  staying on.
- "Always run it flat before charging" — lithium batteries do not
  need that. The manual's full cycles are for new batteries and every
  25 cycles, not everyday use.
- "An original battery stays new on the shelf" — lithium batteries
  age in storage too; years-old original stock may have lost capacity.
  Ask about the year.

## Sources

- M9 manual, "Charging the battery" (LEDs, 80%/100% times and shot
  counts, new-battery cycles, built-in backup battery):
  https://leica.manymanuals.com/film-cameras/m9/instruction-manual-19977/21
- Leica Wiki: Digital-M power supply (14463/14470 chargers, 14464
  battery):
  https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=DIGITAL-M_POWER_SUPPLY&oldid=32490
- Leica USA product page for the 14470 charger:
  https://www.leicacamerausa.com/leica-battery-charger-for-m8-m9-system-cameras.html
- 1.196 firmware notes (power management, 3-year replacement advice):
  https://blog.bergencountycamera.com/2012/08/leica-m9-firmware-v-1-196/
- Community battery-life tests (new batteries about 400+ shots, more
  with little screen use): Ken Rockwell's M9 review
  https://KENROCKWELL.COM/leica/m9.htm ; Amateur Photographer M9
  review (about 400–500 shots after a few cycles)
  https://other.kelsey.host/amateurphotographer/review/leica-m9/9/
- Current original battery marked 1860 mAh: Leica's BP-SCL1 product
  page and B&H
  https://www.bhphotovideo.com/c/product/1864127-REG/leica_420_220_020_000_bp_scl1_lithium_ion_battery_pack.html
