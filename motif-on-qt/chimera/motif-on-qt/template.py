pkgname = "motif-on-qt"
pkgver = "0.1_git202612231406"
pkgrel = 0
_commit = "f1d35da8f62240d230c74419c90cbe2c1fc75373"
build_style = "cmake"
configure_args = ["-DMQ_BUILD_EXAMPLES=OFF", "-DMQ_BUILD_XVIEW_CLIENTS=ON"]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["libtirpc-devel", "qt6-qtbase-devel"]
# only a static library and headers, so one package: build against it with
# makedepends = ["motif-on-qt"]
depends = ["libtirpc-devel", "pkgconf", "qt6-qtbase-devel"]
pkgdesc = "Motif, Athena, Xt, Xlib, XForms and XView C APIs on Qt 6"
license = "LGPL-2.1-or-later AND MIT AND custom:xview"
url = "https://github.com/staalmannen/motif-on-qt"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "0e126c53d4089daee8b5713b7d818e33248155f30dd53383b4bfab13131c51e5"
# the static archive must not hold LTO bitcode; the tests need the examples
options = ["!lto", "!check"]


def post_install(self):
    self.uninstall("usr/share/doc")
    # the vendored X11 and Xt headers carry their MIT notices themselves
    self.install_license("LICENSE.LGPL")
    self.install_license("src/xview/LEGAL_NOTICE", name="LEGAL_NOTICE.xview")


@subpackage("xview-clients-qtify")
def _(self):
    self.pkgdesc = "XView's OPEN LOOK clients (clock, textedit, cmdtool, props) on Qt 6"
    self.license = "custom:xview"
    self.depends = []
    self.provides = ["xview-clients=3.2"]
    progs = ["clock", "textedit", "cmdtool", "shelltool", "props"]
    return (
        [f"usr/bin/{p}" for p in progs]
        + [f"usr/share/man/man1/{p}.1" for p in progs]
        + ["usr/share/openwin", "etc/X11/xview"]
    )
