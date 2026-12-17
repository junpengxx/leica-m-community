<p align="center"><a href="../../03-指南与自查/黄斑对焦自查.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/comprobar-telemetro.md">🇪🇸 Español</a></p>

# M9 family rangefinder (patch) focus check

> Model：跨机型 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: rangefinder patch, rangefinding, focus error, infinity, calibration, CLA

> **Applies to: M9 / M9-P / M-E / M Monochrom (CCD version).** All four share the same finder/rangefinder system; the three checks apply to all. Two differences: the M-E has no frameline preview lever (irrelevant to these checks), and the vertical-adjustment access differs — behind the red dot on the M9 / M-E, but behind the small decorative screw in that spot on the M9-P / M Monochrom, which have no red dot ("removing the red dot" below applies only to the M9 / M-E).

**In short: judge accuracy first with three checks — infinity, close-range test shots, and vertical alignment — then decide on repair; don't start by turning screws.**

## Background: what "accurate" means

The patch at the centre of the viewfinder shows two images: the scene seen
directly and the image reflected by the rangefinder. Turning the focus ring
moves them sideways; when they coincide into one, the lens is focused at
that distance.

Rangefinder problems therefore come in three typical shapes:

- **Horizontal offset**: the lens is at infinity but the two images still
  fall slightly short of coinciding (or coincide early). The most common
  calibration drift.
- **Vertical offset**: the two images are displaced up/down and never merge
  however you turn the ring. Often a sign of a knock or drifted adjustment,
  and tiring to look through.
- **Linearity problem**: accurate at infinity, wrong at close range (or the
  reverse). The ratio of rangefinding across distances is off; a simple
  shift will not fix it.

Separately, a dim, foggy patch with soft edges means the finder/rangefinder
optics are dirty or aged. That is not calibration, and it is also not a
DIY disassembly job.

## The three checks

You need a lens with a normal focus throw that you trust (35mm or 50mm;
longer and faster lenses reveal error more clearly and suit inspection).
Keep your eye centred on the finder; glasses wearers should first confirm
the patch edges are clearly visible. Keep the camera steady and choose
targets with clean edges.

### Check 1: infinity

1. Turn the lens to infinity (to the stop).
2. Aim at a **very distant** building edge, antenna, or far hillside — as
   far as possible, ideally over a kilometre (calibration references use
   targets 3 km or more away, or the moon/stars); a few hundred metres is
   only a rough check, and a building a few dozen metres away is not
   infinity and will mislead you.
3. The two images in the patch should coincide exactly, with no horizontal
   and no vertical offset.
4. Turn the ring slightly back from infinity: the images should separate
   smoothly, and coincide again exactly at the infinity mark when you
   turn back.

### Check 2: close-range test shots

1. With a fast lens wide open (or nearly), photograph high-contrast text,
   book spines, or a ruler at about 0.7–1 m. Keep the target parallel to
   the camera; if you shoot a ruler at an angle, note which mark you
   focused on.
2. Take 3–5 shots of the same target, refocusing each time; one frame
   proves nothing.
3. Check actual focus at 100% on a computer. If it looks right in the patch
   but focus lands consistently in front of or behind the target in every
   frame, there is a calibration problem. Don't judge on the camera's
   small screen — you can't see clearly enough enlarged.
4. If you can, add a mid-distance test (about 10 m is the usual check point; 3–5 m as a rough fallback): infinity, close, and
   mid-range all accurate is what "accurate" really means.

### Check 3: vertical alignment

1. Aim at a clear horizontal line (a distant roofline, a window frame) and
   turn the ring until the two images coincide sideways.
2. See whether the horizontal line is displaced up/down inside the patch,
   broken into two levels.
3. A vertical offset present at both infinity and close range, unchanged by
   focusing, is a vertical calibration problem. Do not try to cancel it
   with the horizontal adjustment.

## Rule out the lens before blaming the body

An inaccurate patch is not necessarily the body's fault. Cross-check first:

- Repeat the three checks with a second lens on the same body: the same
  error with both lenses points to the body; error with only one points to
  that lens (focus cam, element position, etc.).
- Try the same lens on another body (a friend's or a shop's): same logic.
- Mind focus-and-recompose error: focusing close at a wide aperture and then
  swinging the camera moves the focus plane. That is not a focus fault.
  During test shots, do not recompose — shoot what you focused on.
- Some fast lenses have focus shift (focus moves as you stop down). Test at
  the aperture you intend to shoot at; don't test wide open, shoot stopped
  down two stops, and blame the body.

Only send the body in once it is confirmed, and tell the repairer exactly
what you found: which check failed, by how much, with which lens. That is
far more useful than "it front-focuses".

## What to do with the result

- Infinity, close range, and vertical all accurate: no problem.
- Only infinity slightly off, close range off the same way: horizontal
  calibration drift. Community DIY tutorials exist, but see the risks
  below; without experience, send it in, or have it calibrated during a
  CLA (full service).
- Infinity accurate, close range off: a linearity problem needing repeated
  iterative calibration at infinity and close range. Send it to a
  professional; do not experiment.
- Vertical offset, or a dim/foggy patch: send it in for inspection; don't
  open it up yourself. Vertical adjustment involves fussier access and
  tools, and getting it wrong disturbs the horizontal alignment too.

## Risks of adjusting it yourself (stated plainly)

Community tutorials do describe two user-accessible adjustments (horizontal
/infinity and vertical), but "adjustable" does not mean "suitable for
beginners":

- The adjustment points are small; ill-fitting tools slip and scratch, and
  pressing on the rangefinder arm can turn mere drift into mechanical damage.
- Vertical adjustment means removing the red dot and using a special eccentric tool through its hole (M8/M9 need the special tool, not the hex key used from the M240 on);
  small parts and poorly redone sealing leave marks that hurt appearance
  and resale value.
- Adjusting infinity without verifying close range easily produces
  "infinity fixed, close range worse"; linearity problems cannot be solved
  with these two adjustments at all.
- Without recording the original position, a botched adjustment cannot be
  undone, and the repairer then has a harder diagnosis.

Conclusion: check it yourself by all means; leave adjustment to a
professional. If you insist on DIY, weigh the cost of failure first, not
just the one success story in a tutorial.

## Notes

- When inspecting a used body, run these checks together with the
  [CCD corrosion check](ccd-corrosion.md): sensor and rangefinder are the
  two most important items on a used M9.
- Targets need enough light. The patch is naturally faint against the light
  or in the dark; don't mistake "hard to see" for "inaccurate" — change
  angle or shade the finder window and look again.
- A recently knocked body that passes all three checks still deserves a
  period of observation; offset can show up later.

## Common misconceptions

- "It coincides on the building opposite, so infinity is fine": not far
  enough; the judgement is invalid.
- "Coincidence in the patch guarantees a sharp photo": the patch shows the
  rangefinder's reading; the lens's actual focus must be verified with test
  shots. The two can disagree.
- "Focus error is one screw-turn away": horizontal, vertical, and linearity
  are three different problems; only the first is relatively simple.
- "Another lens was accurate, so the body is fine": that lens may simply
  compensate the body's error. Agreement across two or more lenses is what
  counts.

## Sources

- Photo.net, rangefinder calibration discussion (lens vs. body first, infinity as reference, linearity adjustment): https://www.photo.net/forums/topic/21815-rangefinder-calibration/
- L-Camera-Forum, the three M rangefinder adjustments and tool risks: https://www.l-camera-forum.com/topic/335096-m11-35mm-summilux-fle-wide-open-f14-infinity-focus-expectation-on-focus-point/page/3/
- Used M buying checks (infinity coincidence test): https://elle-et-lui-photographie.fr/en/journal/leica-m-doccasion-les-points-a-verifier-avant-dacheter
- 35mmc, the three M rangefinder adjustments (horizontal/vertical/linearity) and iterative calibration: https://www.35mmc.com/11/03/2018/leica-rangefinder-well-calibrated/
- Thorsten Overgaard, M9-family rangefinder adjustment (vertical screw behind the logo; on the M9-P / M Monochrom, behind the small decorative screw where the logo would be): https://www.overgaard.dk/leica-M9-digital-rangefinder-camera-page-7.html
