xplot 1.19, a simple data plotter, an XForms program, built from its unmodified source against the
XForms library of motif-on-qt (the genuine XForms 1.2.4 library running
on motif-on-qt's Xlib on Qt): it runs as a Qt application without
libforms or libX11.

Notes on the recipes:

- The source is Debian's copy of the release (upstream's site is gone),
  with Debian's patches: `debian/patches` here, and Debian's
  `.debian.tar.xz` downloaded and its `series` applied in the other
  recipes.
- It forks into the background when given files; the check feeds it data on stdin instead.
- Its help text is installed in `/usr/share/xplot/xplot.help`.
- The check starts the program headless (`QT_QPA_PLATFORM=offscreen`);
  where it has a Quit button, a `MOTIFQT_SCRIPT` clicks it.
