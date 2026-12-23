This package provides a system install of the motif-on-qt headers, libraries and scripts needed to build all other motif-to-qt packages in this repository. It covers Motif, Athena (Xaw) and XForms programs.

XForms' form designer, `fdesign`, is installed as `/usr/lib/motif-on-qt/bin/fdesign` (apart from a system XForms' own), and `motif-on-qt-env` puts that directory first on `PATH`, so builds that run `fdesign -convert` on their forms work unchanged.
