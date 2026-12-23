pkgname = "mancala-qtify"
pkgver = "1.0.3"
pkgrel = 0
hostmakedepends = ["motif-on-qt"]
makedepends = ["motif-on-qt"]
provides = [f"mancala={pkgver}"]
pkgdesc = "Mancala, the count-and-capture board game, an XForms program on Qt"
license = "Artistic-1.0"
url = "https://packages.debian.org/sid/mancala"
# Debian's copy of the release (upstream is gone)
source = f"https://deb.debian.org/debian/pool/main/m/mancala/mancala_{pkgver}.orig.tar.gz"
sha256 = "ca9fcacb687caea88a16d8ed0eacbbcc96235d591764c3ed92e9843a5f64eee8"
# motif-on-qt-env points at the build machine's library
options = ["!cross"]


# Motif on Qt's -lforms, -lX11 and fdesign, through motif-on-qt-env
def build(self):
    self.do(
        "sh",
        "-c",
        'eval "$(motif-on-qt-env)" && '
        + 'rm -f xform.c xform.h && make mancala xmancala CC="${CC:-cc}" OPTIM="$CFLAGS $CPPFLAGS" LDOPT="$LDFLAGS" XINCDIR= XLIBDIR= XLIBS="-lforms -lX11"',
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
        'QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=10000 MOTIFQT_SCRIPT="wait 500; click Rules; wait 300; click Quit" ./xmancala',
        env={"HOME": str(self.chroot_cwd)},
    )


def install(self):
    self.install_bin("xmancala", name="xmancala")
    self.install_bin("mancala", name="mancala")
    self.install_bin("mancala-text", name="mancala-text")
    self.install_file("mancala.6", "usr/share/man/man6", name="mancala.6")
    self.install_link("usr/share/man/man6/xmancala.6", "mancala.6")
    self.install_link("usr/share/man/man6/mancala-text.6", "mancala.6")
    self.install_file(
        self.files_path / "mancala.desktop", "usr/share/applications"
    )
