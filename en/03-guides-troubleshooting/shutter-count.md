<p align="center"><a href="../../03-指南与自查/快门数怎么看.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/contador-disparos.md">🇪🇸 Español</a></p>

# How to check the M9 family shutter count

> Model：跨机型 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: shutter count, hidden menu, service menu, NumExposures, CCD ID

> **Applies to: M9 / M9-P / M-E / M Monochrom (CCD version).** Entry to the hidden menu and reading NumExposures are recorded on all four; the method is the same. Difference: the calibration items inside (e.g. Colour Shading on the colour models) vary by model and firmware — on any of them, look at the count only and change nothing.

**In short: the M9's normal menus show no shutter count; read NumExposures under Body Debug Data in the hidden menu — look only, change nothing, then power off.**

## Background: why it is hidden

The M9 generation has no user-facing shutter counter. You have not missed
it; it is not there. The hidden (service) menu circulating in the community
is an unofficial method Leica never published in the manual. Entry is recorded on the M9 / M9-P / M-E / M Monochrom (CCD version). Besides the
counter it contains calibration items for repair technicians, so remember
one rule before entering: **look, don't touch**.

The count tells you how many times the body has fired; it is not proof of
condition. Care, storage, drops, and sensor corrosion are not in this
number. When buying used, read it together with the
[CCD corrosion check](ccd-corrosion.md) and
[rangefinder check](rangefinder-check.md).

## Steps

1. Power on; make sure the battery has charge and the baseplate is fitted.
2. Press **DELETE**, then on the direction pad: **Up, Up, Down, Down, Down,
   Down, Left, Left, Left, Right, Right, Right**, then press **INFO**.
3. Find **Body Debug Data**, enter with SET, and look at **NumExposures** —
   that is the shutter count. Write it down or photograph the screen.
4. In the same menu, **Hardware IDs** shows the CCD ID (the community rule
   of thumb for sensor generation; see the
   [CCD corrosion check](ccd-corrosion.md)).
5. Power off to exit. Do not explore other items in the hidden menu.

> Warning: the hidden menu contains service calibration items such as Colour
> Shading and Black Level, meant for repair technicians. **Do not open or
> change them** — wrong values affect image quality and you cannot restore
> them yourself. Just read the numbers, then power off.

## Disagreement on the button sequence (stated plainly)

Sources record the sequence slightly differently; know this before you
start pressing things at random:

- The version above (Right ×3) is the most widely circulated; PetaPixel and
  similar tutorials use it too.
- Some sources say Right ×1 or Right ×2; an early source gives a completely different
  sequence (Right ×4, Left ×3, Right ×1, then INFO, without DELETE).
- If it does not open first try: power off and repeat the version above,
  pressing each step firmly and not too fast. Only then try a variant.
  **Do not** mash button combinations in the normal menus, and do not open
  hidden-menu items to "see what they do".

## What NumExposures means and how to read it

- It is the body's internal exposure count — the shutter count. Test shots
  during inspection count too, so the number rising by a few after a
  seller's demonstration is normal.
- Against the body's age it is only a rough guide: a roughly 10-year-old
  body showing 30000 averages about 3000 shots a year, a normal intensity;
  one showing 3000 was either little used or needs its condition and
  paperwork checked. Averages are only a reference — professional use and
  shelf-kept collecting differ enormously.
- No official Leica shutter-life rating for the M9 has been found. "Rated for X hundred
  thousand" figures online are estimates; do not treat them as a red line.
  A high number does not mean imminent failure, and a low number does not
  mean no problems.
- The real warning sign is a mismatch: heavy cosmetic wear with a tiny
  count, or a seller's story that contradicts the number. Then ask for
  service paperwork and check sensor and rangefinder instead of arguing
  about the number alone.

## Another route: the number inside photo files (community experience)

The community also found that M8/M9-generation photos carry an EXIF field
called ImageUniqueID containing a hexadecimal number that converts to the
same count as NumExposures (many community cross-checks agree, but it is
not an official field and occasional differing readings are on record —
do not call a small difference fraud). DNG+JPEG counts as one exposure. For example, hex `2710` converts to 10000 in
decimal. This is likewise unofficial; Leica has not documented the field.

Its use is remote checking: if a seller cannot enter the hidden menu, ask
for a freshly shot original file, read the EXIF, convert, and compare with
the claimed count. It must be the original file — messaging apps usually
strip EXIF when compressing/forwarding. A missing field does not prove
fraud; first confirm the file is original.

## Can the count be reset?

- There is no user reset method and no menu option for it.
- One source states Leica does not reset the counter when replacing the
  sensor (single source; treat as community experience).
- What happens to the count after shutter or main-board replacement has no
  published, consistent answer (to be verified). For heavily repaired
  bodies the number is only a reference; service paperwork decides.
- So do not treat the count as unforgeable proof, and do not skip the
  corrosion and rangefinder tests because the number looks nice. It is one
  link in the inspection chain, not the whole chain.

## Notes

- Before entering the hidden menu, know the two numbers you want:
  NumExposures and CCD ID. Read them and power off; do not open calibration
  items out of curiosity.
- At an in-person inspection, operate it yourself or watch the seller do it,
  and take a photo on the spot so the number is tied to this body.
- Record the number with the date. A dated record is what has comparison
  value later, for resale or repair.

## Common misconceptions

- "The count must be in the menu somewhere": not in the M9's normal menus;
  the hidden menu is the only unofficial route.
- "Low count = healthy sensor": unrelated. A low-count body can still be
  corroded; the sky test is mandatory.
- "It won't open, so the body is broken": usually a sequence variant or
  presses that were too fast. Power off and retry; do not mash buttons.
- "The hidden menu can optimise image quality": Colour Shading and Black
  Level are service calibrations. Without the equipment and reference light
  source you will only make things worse, irreversibly.

## Sources

- PetaPixel, shutter-count guide (M-series hidden-menu sequence, NumExposures): https://petapixel.com/camera-shutter-count/
- Morten Albek, M9 hidden menu and calibration-item warning: https://www.mortenalbek.com/leica-m9-and-the-hidden-menu-you-shouldnt-know-about/
- Stefan Groenveld, CCD ID and the "not reset on sensor replacement" claim (Right ×1 variant): https://stefangroenveld.com/2026/an-affordable-yet-high-quality-introduction-to-the-leica-m-world/
- GetDPI forum, community record of the EXIF ImageUniqueID hex conversion: https://forum.getdpi.com/forum/index.php?threads/frame-count-on-m9.13922/
- La Vida Leica, hidden-menu sequence (Right ×3) and NumExposures on M9/M Monochrom/M-E: https://lavidaleica.com/content/service-mode-m9mmm-e-cameras


## Service menu in detail

The hidden menu is the service (engineering) menu for technicians. Enter with DELETE, then Up Up Down Down Down Down Left Left Left Right Right Right, then INFO.

It shows Body Debug Data (including NumExposures), Hardware IDs (CCD ID, CCD Board ID, Control Brd ID, M16C ID), and calibration items such as Colour Shading and Black Level. Read only; change nothing; power off to exit.
