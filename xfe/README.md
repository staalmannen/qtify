Xfe 2.2.0 (X File Explorer: a file manager, with the xfw text editor, the
xfi image viewer, the xfp package viewer and the xfa archive tool), a FOX
program, built from its unmodified source against
[fox-made-qt](../fox-made-qt) (the genuine FOX 1.6 running on motif-on-qt's
Xlib on Qt): it runs as a Qt application without libFOX or libX11.

Notes on the recipes:

- The source is upstream's release from SourceForge (identical to
  Debian's `xfe_2.2.0.orig.tar.xz`).
- `fox-made-qt-env` sets the paths for fox-config, FOX and motif-on-qt.
- `-Wl,--allow-multiple-definition`: xfe's `foxhacks.cpp` redefines about
  a hundred FOX functions, which works against a shared libFOX; with
  fox-made-qt's static one the linker keeps xfe's copies first, as the
  shared library would.
- `--disable-sn` (startup notification needs xcb) and `--without-xrandr`
  (the real client library) leave out X extensions.
- The automounter (udisks2, libnotify) is built as in Debian's xfe; the
  polkit actions are not (they need pkexec at build time).
- The check starts xfe, xfw and xfi headless (`QT_QPA_PLATFORM=offscreen`).
  xfp and xfa crash when run from the build tree, before their icons are
  installed, with real FOX on X11 too.
- Chimera builds with `hardening = ["!int"]`: xfe's `xf_hashfile`
  (src/xfeutils.cpp) hashes file contents in a signed 64-bit integer that
  overflows, and cbuild's signed-overflow trap stopped xfe at start (an
  upstream bug, the same with real FOX).
