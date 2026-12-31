Dillo 3.3.0, a small and fast web browser (tabs, cookies, HTTPS, PNG,
JPEG, GIF, SVG and WebP images), an FLTK program, built from its
unmodified source against [fltk-made-qt](../fltk-made-qt) (the genuine
FLTK 1.3 running on motif-on-qt's Xlib on Qt): it runs as a Qt
application without libfltk or libX11. Its menus, form
controls (check boxes, combo boxes, scroll bars) and file dialogs are
Qt's.

Notes on the recipes:

- The source is upstream's release from dillo-browser.org (identical to
  Debian's `dillo_3.3.0.orig.tar.gz`, which Debian checks against
  upstream's signature).
- `fltk-made-qt-env` sets the paths for fltk-config, FLTK and motif-on-qt;
  Dillo's configure finds fltk-config on PATH.
- TLS is OpenSSL (Chimera: OpenSSL 4); WebP and Brotli are on as in
  Debian's dillo. Downloads go through wget (wget2 on Chimera), which
  Dillo runs.
- The check starts Dillo headless (`QT_QPA_PLATFORM=offscreen`) on its
  start page.
- Dillo draws its own tooltips (small FLTK windows); those stay Dillo's.
- Chimera builds with `hardening = ["!int"]`: Dillo's
  `ConstString::hashValue` (lout/object.cc) hashes strings in a signed
  `int` that overflows, and cbuild's signed-overflow trap stopped Dillo at
  start (an upstream bug, the same with real FLTK).
