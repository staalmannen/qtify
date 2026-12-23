pkgname = "xplot-qtify"
pkgver = "1.19"
pkgrel = 0
hostmakedepends = ["motif-on-qt"]
makedepends = ["motif-on-qt"]
provides = [f"xplot={pkgver}"]
pkgdesc = "xplot, a simple data plotter, an XForms program on Qt"
license = "GPL-2.0-or-later"
url = "https://packages.debian.org/sid/xplot"
# Debian's copy of the release (upstream is gone), and Debian's patches
source = [
    f"https://deb.debian.org/debian/pool/main/x/xplot/xplot_{pkgver}.orig.tar.gz",
    f"https://deb.debian.org/debian/pool/main/x/xplot/xplot_{pkgver}-11.debian.tar.xz",
]
source_paths = [".", "debian-pkg"]
sha256 = [
    "aded1c33dc8393c02d95d5fe4b5c7c7c8289a8c3aa74706af1a962b95518277d",
    "7445b74d7130fe9472ffb6c3e9fe260c0f715981ad1440288acb543d71861df4",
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
        + 'printf "CC=\'%s\'\\nCFLAGS=\'%s\'\\nLIBNAME=fli\\nINSTALL1=\\nINSTALL2=\\n" "${CC:-cc}" "-c -I.. -I. $CPPFLAGS $CFLAGS" > libfli/lib/cbuild.def && make -C src xplot CC="${CC:-cc}" PREFIX=/usr',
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
        'printf "0 0\\n1 1\\n2 4\\n3 9\\n" | QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=1500 ./src/xplot',
        env={"HOME": str(self.chroot_cwd)},
    )


def install(self):
    self.install_bin("src/xplot", name="xplot")
    self.install_file("src/xplot.1", "usr/share/man/man1", name="xplot.1")
    self.install_file("xplot.help", "usr/share/xplot", name="xplot.help")
