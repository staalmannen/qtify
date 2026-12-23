pkgname = "xcolmix-qtify"
pkgver = "1.07"
pkgrel = 0
hostmakedepends = ["motif-on-qt"]
makedepends = ["motif-on-qt"]
provides = [f"xcolmix={pkgver}"]
pkgdesc = "xcolmix, an RGB colour mixer, an XForms program on Qt"
license = "GPL-2.0-or-later"
url = "https://packages.debian.org/sid/xcolmix"
# Debian's copy of the release (upstream is gone), and Debian's patches
source = [
    f"https://deb.debian.org/debian/pool/main/x/xcolmix/xcolmix_{pkgver}.orig.tar.gz",
    f"https://deb.debian.org/debian/pool/main/x/xcolmix/xcolmix_{pkgver}-11.debian.tar.xz",
]
source_paths = [".", "debian-pkg"]
sha256 = [
    "1955698b1d9e62d9af8eef8f544e4509025785c49bef914296fa90987780ef17",
    "47950fc377f9eae2e666327d536e31cf8da29d7cd49c34ae9603b9d3b237237b",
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
        + 'cd src && make final CC="${CC:-cc}" STDCFLAGS="-c $CFLAGS $CPPFLAGS" STDLFLAGS="$LDFLAGS"',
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
        'cd src && QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=10000 MOTIFQT_SCRIPT="wait 500; click Lookup; wait 300; click Dismiss; wait 300; click Quit" ./xcolmix',
        env={"HOME": str(self.chroot_cwd)},
    )


def install(self):
    self.install_bin("src/xcolmix", name="xcolmix")
    self.install_file("src/xcolmix.1", "usr/share/man/man1", name="xcolmix.1")
