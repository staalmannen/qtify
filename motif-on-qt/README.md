This package provides a system install of the motif-on-qt headers, libraries and scripts needed to build all other motif-to-qt packages in this repository. It covers Motif, Athena (Xaw), XForms and XView programs. Building XView programs needs libtirpc's headers (Sun RPC), which the package pulls in.

XForms' form designer, `fdesign`, is installed as `/usr/lib/motif-on-qt/bin/fdesign` (apart from a system XForms' own), and `motif-on-qt-env` puts that directory first on `PATH`, so builds that run `fdesign -convert` on their forms work unchanged.

## XView clients

The recipes also build XView's own programs from motif-on-qt's copy of
XView 3.2p1.4 and split them into their own package, `xview-clients-qtify`
(on Chimera `motif-on-qt-xview-clients`, as cports names subpackages by a
suffix):

- `clock`, the OPEN LOOK clock
- `textedit`, the editor
- `cmdtool` and `shelltool`, the terminals
- `props`, the workspace properties

With them come XView's help texts (`/usr/share/openwin/help`, shown by the
Help key) and the text and terminal windows' menu and key files
(`/etc/X11/xview`). They need Qt and libtirpc at run time, no X server.

`props`' Localization category reads files that came with Sun's
OpenWindows, not with XView, and says so; real XView's `props` does the same.
