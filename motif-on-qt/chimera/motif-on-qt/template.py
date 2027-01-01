pkgname = "motif-on-qt"
pkgver = "0.1_git202701011138"
pkgrel = 0
_commit = "5e6f37e75b22ceb6819a9e87a1ece4d443060eee"
build_style = "cmake"
configure_args = ["-DMQ_BUILD_EXAMPLES=OFF", "-DMQ_BUILD_XVIEW_CLIENTS=ON"]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = [
    "fontconfig-devel",
    "freetype-devel",
    "libtirpc-devel",
    "qt6-qtbase-devel",
]
# only a static library and headers, so one package: build against it with
# makedepends = ["motif-on-qt"]
depends = [
    "fontconfig-devel",
    "freetype-devel",
    "libtirpc-devel",
    "pkgconf",
    "qt6-qtbase-devel",
]
pkgdesc = "Motif, Athena, Xt, Xlib, XForms and XView C APIs on Qt 6"
license = "LGPL-2.1-or-later AND MIT AND custom:xview"
url = "https://github.com/staalmannen/motif-on-qt"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "10dbfb135dd7352f97caf4d4ee920b2678613ab5172fe9ad1e8f6e19febc0052"
# the static archive must not hold LTO bitcode; the tests need the examples
options = ["!lto", "!check"]


def post_install(self):
    self.uninstall("usr/share/doc")
    # the vendored X11 and Xt headers carry their MIT notices themselves
    self.install_license("LICENSE.LGPL")
    self.install_license("src/xview/LEGAL_NOTICE", name="LEGAL_NOTICE.xview")
    self.install_license(
        "src/xview/LEGAL_NOTICE", pkgname="motif-on-qt-xview-clients"
    )


# cports names subpackages by a suffix: motif-on-qt-xview-clients, which is
# xview-clients-qtify in the other formats
@split("xview-clients")
def _(self):
    self.subdesc = "XView's OPEN LOOK clients (clock, textedit, cmdtool, props)"
    self.license = "custom:xview"
    self.depends = []
    self.provides = [f"xview-clients-qtify={pkgver}-r{pkgrel}"]
    self.options = ["etcfiles"]
    progs = ["clock", "textedit", "cmdtool", "shelltool", "props"]
    return (
        [f"usr/bin/{p}" for p in progs]
        + [f"usr/share/man/man1/{p}.1" for p in progs]
        + [
            "usr/share/openwin",
            "etc/X11/xview",
            "usr/share/licenses/motif-on-qt-xview-clients",
        ]
    )
