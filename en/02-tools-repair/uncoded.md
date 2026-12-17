<p align="center"><a href="../../02-工具与修复/uncoded镜头元数据修正.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/uncoded.md">🇪🇸 Español</a></p>

# uncoded lens-metadata fixer [M9 tool]

> Model：M9 ｜ Type：Tools & Repair

[Back to repair tools](README.md) | [Back to home](../README.md)
Keywords: 6-bit, borrowed code, third-party lens, DNG metadata, wrong lens name, macOS

In one line: when a third-party lens borrows a Leica 6-bit code, the
DNG records the borrowed lens's name — this Mac utility rewrites the
metadata to the lens you actually used.

| Item | Details |
|---|---|
| Author | @arthursoares |
| Repository | https://github.com/arthursoares/uncoded |
| Licence | GPL-3.0 |
| Type | Post-processing fix (rewrites lens metadata in already-shot DNG files, never touches the camera) |
| Works with | macOS 14 or later; author confirmed 2026-12-12: cannot yet auto-detect M8/M9 6-bit lens codes; manual lens selection should work but is unverified on real M9 files (manual workflow, unverified) |

## What it is

Third-party lenses have no 6-bit code of their own, so a common
trick is to borrow the code of a similar Leica lens (painted dots or
a coded adapter) so the body applies the right vignetting and
colour-shift correction. The price: EXIF/DNG metadata names the
borrowed lens, which makes organising and filtering photos by lens
wrong afterwards.

uncoded fixes exactly that: on a Mac it rewrites the wrong lens
metadata in your DNG files to the lens you really used. The image
itself is untouched; only the label changes.

Who it is for: regular users shooting borrowed-code third-party or
vintage lenses who care about a tidy archive. The coding system and
borrowing method are explained in
[lens detection and 6-bit coding](../03-guides-troubleshooting/lens-detection-6bit.md).

## Notes

- M8/M9 is manual-selection only and unverified: try it on copies of a
  few DNG files first and confirm Lightroom etc. read them fine
  before batch-processing originals.
- Back up originals before rewriting metadata; batch mistakes are
  hard to undo file by file.
- macOS 14 or later only. This archive only links to the original repository.

## Related projects

- [Lens detection and 6-bit coding](../03-guides-troubleshooting/lens-detection-6bit.md): why and how codes are borrowed — read this first
- [CornerFix wide-angle colour-shift correction](cornerfix.md): edge colour shift that borrowed codes cannot fully fix

## Copyright

This tool belongs to its author, @arthursoares, licence GPL-3.0.
This page is a community introduction; please download from the
original repository. Authors wishing to claim, update or remove
their work: contact the maintainer.
