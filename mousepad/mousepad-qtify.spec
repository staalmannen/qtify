# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --undefine=_disable_source_fetch mousepad-qtify.spec
%global gsvver 4.8.4
# the static archives Mousepad links must not hold LTO objects of another
# compiler's
%global _lto_cflags %{nil}

Name:           mousepad-qtify
Version:        0.5.10
Release:        1%{?dist}
Summary:        Mousepad, the Xfce text editor (GTK 3), built on Qt with GTK made Qt
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://docs.xfce.org/apps/mousepad/start
# Debian's copy of the Mousepad release; GtkSourceView 4 from GNOME, built
# into the program
Source0:        https://deb.debian.org/debian/pool/main/m/mousepad/mousepad_%{version}.orig.tar.bz2
Source1:        https://download.gnome.org/sources/gtksourceview/4.8/gtksourceview-%{gsvver}.tar.xz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  intltool
BuildRequires:  gettext
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(fribidi)
BuildRequires:  gtk-made-qt-devel
Provides:       mousepad = %{version}-%{release}
Conflicts:      mousepad

%description
Mousepad is the Xfce desktop's text editor. This package builds its
unmodified GTK 3 source, with the GtkSourceView 4 library it edits with,
against GTK made Qt: it runs as a Qt application without GTK.

%prep
%setup -q -n mousepad-%{version} -a 1

%build
# GtkSourceView: its build makes a shared library, which would take the
# name of the system's (built on GTK); Mousepad links the static archives
# it makes on the way, from the build tree. gtk-made-qt-env puts its own
# -L in front of LDFLAGS
export CFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
eval "$(gtk-made-qt-env)"
meson setup gsv-build gtksourceview-%{gsvver} --prefix=%{_prefix} \
  -Dgir=false -Dvapi=false -Dinstall_tests=false -Dgtk_doc=false
ninja -C gsv-build %{?_smp_mflags}
mkdir -p gsv-pc
cat > gsv-pc/gtksourceview-4.pc <<PC
Name: gtksourceview-4
Description: GtkSourceView from its build tree, for Mousepad only
Version: %{gsvver}
Requires: glib-2.0 gobject-2.0 gio-2.0 gtk+-3.0 libxml-2.0 fribidi
Libs: -L$PWD/gsv-build/gtksourceview -L$PWD/gsv-build/gtksourceview/completion-providers/words -Wl,--whole-archive,-lgtksourceview-4core,-lgtksourceview-4completionwords,--no-whole-archive
Cflags: -I$PWD/gtksourceview-%{gsvver} -I$PWD/gsv-build
PC
export PKG_CONFIG_PATH="$PKG_CONFIG_PATH:$PWD/gsv-pc"
%configure --disable-shared --enable-gtksourceview4 \
  --disable-plugin-gspell --disable-plugin-shortcuts
# libmousepad is linked whole: its resources (the menus) register from a
# constructor that nothing else references
%make_build mousepad_LDADD='-Wl,--whole-archive,.libs/libmousepad.a,--no-whole-archive $(GLIB_LIBS) $(GMODULE_LIBS) $(GTK_LIBS)'

%install
%make_install
rm -f %{buildroot}%{_libdir}/libmousepad.a %{buildroot}%{_libdir}/libmousepad.la
# GtkSourceView's language and style files, where only this program looks:
# the wrapper adds them after the system's data directories
install -d %{buildroot}%{_prefix}/lib/mousepad-qtify %{buildroot}%{_datadir}/mousepad-qtify
mv %{buildroot}%{_bindir}/mousepad %{buildroot}%{_prefix}/lib/mousepad-qtify/mousepad
DESTDIR=$PWD/gsv-root meson install -C gsv-build --no-rebuild >/dev/null
cp -r gsv-root%{_datadir}/gtksourceview-4 %{buildroot}%{_datadir}/mousepad-qtify/
cat > %{buildroot}%{_bindir}/mousepad <<'SH'
#!/bin/sh
# GtkSourceView's language and style files of this build come after any
# the system has
XDG_DATA_DIRS="${XDG_DATA_DIRS:-/usr/local/share:/usr/share}:/usr/share/mousepad-qtify"
export XDG_DATA_DIRS
exec /usr/lib/mousepad-qtify/mousepad "$@"
SH
chmod 755 %{buildroot}%{_bindir}/mousepad
%find_lang mousepad

%check
# the main window, headless, with the schema from the build tree
mkdir -p check-home/schemas
cp mousepad/org.xfce.mousepad.gschema.xml check-home/schemas/
glib-compile-schemas check-home/schemas
GSETTINGS_SCHEMA_DIR=$PWD/check-home/schemas GSETTINGS_BACKEND=memory XDG_CONFIG_HOME=$PWD/check-home \
  QT_QPA_PLATFORM=offscreen GTKQT_AUTOQUIT=1500 ./mousepad/mousepad

%files -f mousepad.lang
%license COPYING
%doc AUTHORS NEWS README.md
%{_bindir}/mousepad
%{_prefix}/lib/mousepad-qtify/
%{_datadir}/mousepad-qtify/
%{_datadir}/applications/org.xfce.mousepad.desktop
%{_datadir}/applications/org.xfce.mousepad-settings.desktop
%{_datadir}/glib-2.0/schemas/org.xfce.mousepad.gschema.xml
%{_datadir}/icons/hicolor/*/apps/org.xfce.mousepad.*
%{_datadir}/metainfo/org.xfce.mousepad.appdata.xml
%{_datadir}/polkit-1/actions/org.xfce.mousepad.policy

%changelog
* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 0.5.10-1
- Mousepad 0.5.10 with GtkSourceView 4.8.4 built against GTK made Qt
