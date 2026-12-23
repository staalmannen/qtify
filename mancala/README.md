Mancala 1.0.3, the count-and-capture board game (xmancala, and the text version mancala), an XForms program, built from its unmodified source against the
XForms library of motif-on-qt (the genuine XForms 1.2.4 library running
on motif-on-qt's Xlib on Qt): it runs as a Qt application without
libforms or libX11.

Notes on the recipes:

- The source is Debian's copy of the release (upstream's site is gone).
- Its build turns `xform.fd` into C with `fdesign -convert`: XForms' form designer comes with motif-on-qt (`/usr/lib/motif-on-qt/bin/fdesign`, on PATH under `motif-on-qt-env`), and needs no display.
- Debian has no patches for it, so only the release is downloaded; the desktop file is ours.
- Debian installs the programs in `/usr/games` (the `debian/` recipe does too); the others in `/usr/bin`.
- The check starts the program headless (`QT_QPA_PLATFORM=offscreen`);
  where it has a Quit button, a `MOTIFQT_SCRIPT` clicks it.
