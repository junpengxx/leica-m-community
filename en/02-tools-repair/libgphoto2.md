<p align="center"><a href="../../02-工具与修复/libgphoto2联机库.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/libgphoto2.md">🇪🇸 Español</a></p>

# libgphoto2 tethering library [M9 tool]

> Model：M9 ｜ Type：Tools & Repair

[Back to repair tools](README.md) | [Back to home](../README.md)
Keywords: tethering, USB, PTP, remote capture, gphoto2, open source

In one line: the open-source camera tethering library whose supported
list includes the M9 — the only mature open-source path to connect an
M9 to a computer for transfer and remote capture.

| Item | Details |
|---|---|
| Author | The gphoto project (community maintained) |
| Repository | https://github.com/gphoto/libgphoto2/ |
| Licence | LGPL-2.1 |
| Type | Tethering library (a building block for software, not a ready-made app) |
| Works with | M9 is on the supported list (Image Capture, Configuration); Unix-like systems, mainly Linux, no Windows support |

## What it is

The M9 never got official tethering software. libgphoto2 is the
long-running open-source library that much Linux camera software
(and the gphoto2 command-line tool) uses to talk to cameras over
USB/PTP, and its supported list explicitly includes the M9.

In plain terms: it is a part, not a finished product. Regular users
either use ready-made software built on it or the gphoto2 command
line; developers can call it directly to build their own tools.

What it can do (subject to how deep M9 support goes — tethering here
means file transfer / remote shutter, not flashing or changing
internal camera data):
- Transfer photos straight from camera to computer
- Release the shutter from the computer (the basis of tethered shooting)
- Read basic camera information

Who it is for: developers, and regular users happy with a command
line. For ready-made Windows tethering, see M9 USB-Tethertool below.

## Notes

- It is a library, not an app: decide which front-end or command
  line you will use before installing.
- M9 PTP support is shallow: transfer and remote release do not mean
  changing settings, let alone flashing firmware. Flash via SD card
  the proper way.
- This archive only links to the original repository; downloads and
  documentation live there.

## Related projects

- [M9 USB-Tethertool](m9-usb-tethertool.md): ready-made Windows tethering, the alternative to this library
- [leica-m9-research-public internals](../04-research/leica-m9-research-public.md): research into the M9's USB/PTP interface itself

## Copyright

This project belongs to the gphoto community, licence LGPL-2.1.
This page is a community introduction; please use and download from
the original repository. Authors wishing to claim, update or remove
their work: contact the maintainer.
