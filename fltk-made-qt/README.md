[fltk-made-qt](https://github.com/staalmannen/fltk-made-qt): the genuine
FLTK 1.3.11 toolkit, unmodified, built on motif-on-qt's Xlib, so FLTK
programs build unmodified and run as Qt applications without libX11, with
Qt's file, message, colour and font dialogs, menus, tooltips and widget
look. Static libraries (like motif-on-qt): everything is in the
development package (`fltk-made-qt-dev`, `fltk-made-qt-devel`), which
programs need only at build time.

Notes on the recipes:

- Built from a snapshot of the repository (the Arch PKGBUILD follows git
  master), against the installed motif-on-qt (`-DMOTIF_ON_QT_PREFIX=/usr`).
- libjpeg, libpng and zlib are the system's, as in distributions' FLTK
  (FLTK's bundled copies would put renamed zlib headers on programs'
  include path).
- Programs build with `fltk-made-qt-env` (fltk-config first on PATH, the
  flags for FLTK and motif-on-qt), as with motif-on-qt-env:
  `eval "$(fltk-made-qt-env)"; ./configure`.
- fltk-config and FLTK's interface designer fluid are installed in the
  library's private `bin/` directory, beside a system FLTK's; FLTK's HTML
  documentation is left out.
- The check runs fltk-made-qt's own tests: drawing checks, the Qt dialogs,
  menus, tooltips and look answered by script, and fluid and FLTK's test
  programs started headless. They need a font, so the recipes pull in
  DejaVu for the check.
