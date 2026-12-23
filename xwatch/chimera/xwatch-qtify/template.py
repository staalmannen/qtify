pkgname = "xwatch-qtify"
pkgver = "2.11"
pkgrel = 0
hostmakedepends = ["motif-on-qt"]
makedepends = ["motif-on-qt"]
provides = [f"xwatch={pkgver}"]
pkgdesc = "xwatch, a log file watcher, an XForms program on Qt"
license = "GPL-2.0-or-later"
url = "https://packages.debian.org/sid/xwatch"
# Debian's copy of the release (upstream is gone), and Debian's patches
source = [
    f"https://deb.debian.org/debian/pool/main/x/xwatch/xwatch_{pkgver}.orig.tar.gz",
    f"https://deb.debian.org/debian/pool/main/x/xwatch/xwatch_{pkgver}-17.debian.tar.xz",
]
source_paths = [".", "debian-pkg"]
sha256 = [
    "449c2a394cef98e84cd0b70492af823057a354181ab607aa3422304bc267f015",
    "5236f66bbe31c5c1a14f0603c82d3e91e13a56f96417ca46b9f5124b13a91b04",
]
# motif-on-qt-env points at the build machine's library
options = ["!cross"]


def post_patch(self):
    series = (self.cwd / "debian-pkg/patches/series").read_text().split("\n")
    for p in series:
        p = p.strip()
        if p and not p.startswith("#"):
            self.do("patch", "-p1", "-i", f"debian-pkg/patches/{p}")


# Motif on Qt's -lforms, -lX11 and fdesign, through motif-on-qt-env
def build(self):
    self.do(
        "sh",
        "-c",
        'eval "$(motif-on-qt-env)" && '
        + 'cd src && make final CC="${CC:-cc}" STDCFLAGS="-c $CFLAGS $CPPFLAGS -DMAXCMDLINE=1024" STDLFLAGS="$LDFLAGS"',
        env={
            "CC": self.get_tool("CC"),
            "CFLAGS": self.get_cflags(shell=True),
            "LDFLAGS": self.get_ldflags(shell=True),
        },
    )


def check(self):
    self.do(
        "sh",
        "-c",
        'printf "Dec 23 09:00:00 host test: started\\n" > test.log && QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=1500 ./src/xwatch -colorstring red:started test.log',
        env={"HOME": str(self.chroot_cwd)},
    )


def install(self):
    self.install_bin("src/xwatch", name="xwatch")
    self.install_file("doc/xwatch.man", "usr/share/man/man1", name="xwatch.1")
    self.install_file("debian-pkg/rgb.txt", "usr/share/xwatch", name="rgb.txt")
