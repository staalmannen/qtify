pkgname = "xfe-qtify"
pkgver = "2.2.0"
pkgrel = 0
hostmakedepends = ["fox-made-qt", "gettext", "gmake", "pkgconf"]
makedepends = ["fox-made-qt", "libnotify-devel", "udisks-devel"]
# the checks start FOX programs, which need a font
checkdepends = ["fonts-dejavu-otf"]
provides = [f"xfe={pkgver}"]
pkgdesc = "File manager with editor, image viewer and archive tools, on Qt"
license = "GPL-2.0-or-later"
url = "http://roland65.free.fr/xfe"
source = f"$(SOURCEFORGE_SITE)/xfe/xfe/{pkgver}/xfe-{pkgver}.tar.xz"
sha256 = "24ac8c9a7a25c5ee12f0fb9cb5f78280049bb9327c1c34153263eaca5a0beba6"
# xf_hashfile (src/xfeutils.cpp) hashes in a signed 64-bit integer that
# overflows, which the integer-overflow trap stops at start
hardening = ["!int"]
# fox-made-qt-env points at the build machine's library
options = ["!cross"]


def build(self):
    # FOX on Qt: fox-config, -lFOX-1.6, -lX11 and -lXft from fox-made-qt and
    # motif-on-qt. xfe redefines FOX functions (foxhacks.cpp,
    # moderncontrols.cpp): $FMQ_QT_FIRST_LDFLAGS allows that and links
    # fox-made-qt's painting first, so Qt's looks win and xfe's other
    # changes still do. No X extensions: startup
    # notification needs xcb, XRandR the real client library.
    self.do(
        "sh",
        "-c",
        'eval "$(fox-made-qt-env)" && '
        + 'LDFLAGS="$LDFLAGS $FMQ_QT_FIRST_LDFLAGS" '
        + "./configure --prefix=/usr --disable-sn --without-xrandr && "
        + f"gmake -j{self.make_jobs}",
        env={
            "CC": self.get_tool("CC"),
            "CXX": self.get_tool("CXX"),
            "CFLAGS": self.get_cflags(shell=True),
            "CXXFLAGS": self.get_cxxflags(shell=True),
            "LDFLAGS": self.get_ldflags(shell=True),
        },
    )


def check(self):
    # xfp and xfa need their installed icons, also with real FOX
    self.do(
        "sh",
        "-c",
        "mkdir -p home/.config && for p in xfe xfw xfi; do "
        + "HOME=$PWD/home QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=1500 ./src/$p || exit 1; done",
    )


def install(self):
    self.do("gmake", f"DESTDIR={self.chroot_destdir}", "install")
