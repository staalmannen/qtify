pkgname = "kali-qtify"
pkgver = "3.1"
pkgrel = 0
hostmakedepends = ["motif-on-qt"]
makedepends = ["motif-on-qt"]
provides = [f"kali={pkgver}"]
pkgdesc = (
    "Kali, draws patterns with crystal symmetries, an XForms program on Qt"
)
license = "GPL-2.0-or-later AND custom:kali"
url = "https://packages.debian.org/sid/kali"
# Debian's copy of the release (upstream is gone), and Debian's patches
source = [
    f"https://deb.debian.org/debian/pool/main/k/kali/kali_{pkgver}+dfsg.orig.tar.xz",
    f"https://deb.debian.org/debian/pool/main/k/kali/kali_{pkgver}+dfsg-4.debian.tar.xz",
]
source_paths = [".", "debian-pkg"]
sha256 = [
    "ce5274791689a9c6e4fdaec98dcc203c0ce339d9931c319f7564d875a3501769",
    "b9d0332a6ca03072af22ef115317debdb725dd897c17dd170ba11466d32b83c1",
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
        + 'make CC="${CC:-cc}" FORMSINCL= FORMSLIB=-lforms COPTS="$CPPFLAGS $CFLAGS" LDFLAGS="$LDFLAGS"',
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
        'QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=10000 MOTIFQT_SCRIPT="wait 500; click Quit" ./kali',
        env={"HOME": str(self.chroot_cwd)},
    )


def install(self):
    self.install_bin("kali", name="kali")
    self.install_bin("kaliprint", name="kaliprint")
    self.install_file("debian-pkg/kali.1", "usr/share/man/man1", name="kali.1")
    self.install_link("usr/share/man/man1/kaliprint.1", "kali.1")
    self.install_license("README")
