pkgname = "dillo-qtify"
pkgver = "3.3.0"
pkgrel = 0
hostmakedepends = ["fltk-made-qt", "gmake", "pkgconf"]
makedepends = [
    "brotli-devel",
    "fltk-made-qt",
    "libwebp-devel",
    "openssl4-devel",
]
# the check starts Dillo, which needs a font
checkdepends = ["fonts-dejavu-otf"]
depends = ["wget2"]
provides = [f"dillo={pkgver}"]
pkgdesc = "Small and fast web browser, on Qt"
license = "GPL-3.0-or-later"
url = "https://dillo-browser.org"
source = f"{url}/release/{pkgver}/dillo-{pkgver}.tar.gz"
sha256 = "db1863261d5efbd27b090e430c88064082b891cea1edf7a14e234cca51754f60"
# ConstString::hashValue (lout/object.cc) hashes in a signed int that
# overflows, which the integer-overflow trap stops at start
hardening = ["!int"]
# fltk-made-qt-env points at the build machine's library; /etc/dillo is
# the only place Dillo reads its defaults from (dpidrc finds its plugins)
options = ["!cross", "etcfiles"]


def build(self):
    # FLTK on Qt: fltk-config, -lfltk and -lX11 from fltk-made-qt and
    # motif-on-qt
    self.do(
        "sh",
        "-c",
        'eval "$(fltk-made-qt-env)" && '
        + "./configure --prefix=/usr --sysconfdir=/etc && "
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
    self.do(
        "sh",
        "-c",
        "mkdir -p home && HOME=$PWD/home QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=1500 ./src/dillo",
    )


def install(self):
    self.do("gmake", f"DESTDIR={self.chroot_destdir}", "install")
