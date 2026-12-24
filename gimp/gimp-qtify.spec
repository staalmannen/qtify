# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --undefine=_disable_source_fetch gimp-qtify.spec
# GIMP's own packaging turns LTO off (GNOME/gimp#9633)
%global _lto_cflags %{nil}

Name:           gimp-qtify
Version:        3.2.8
Release:        1%{?dist}
Summary:        KIMP: GIMP 3, the GNU Image Manipulation Program, built on Qt with GTK made Qt
License:        GPL-3.0-or-later AND LGPL-3.0-or-later
URL:            https://www.gimp.org/
# Debian's copy of the release (the same file as download.gimp.org's);
# GIMP's own fix for gexiv2 0.16
Source0:        https://deb.debian.org/debian/pool/main/g/gimp/gimp_%{version}.orig.tar.xz
Source1:        gexiv2-0.16.patch

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  perl
BuildRequires:  ninja-build
BuildRequires:  gettext
BuildRequires:  pkgconfig
BuildRequires:  libxslt
BuildRequires:  shared-mime-info
BuildRequires:  iso-codes-devel
BuildRequires:  gobject-introspection-devel
BuildRequires:  python3-gobject
BuildRequires:  python3-cairo
BuildRequires:  glib-networking
BuildRequires:  gtk-made-qt-devel
BuildRequires:  pkgconfig(babl-0.1)
BuildRequires:  pkgconfig(gegl-0.4)
BuildRequires:  pkgconfig(exiv2)
BuildRequires:  (pkgconfig(gexiv2) or pkgconfig(gexiv2-0.16))
BuildRequires:  pkgconfig(appstream)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(atk)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libmypaint)
BuildRequires:  pkgconfig(mypaint-brushes-2.0)
BuildRequires:  pkgconfig(poppler-glib)
BuildRequires:  pkgconfig(poppler-data)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libheif)
BuildRequires:  pkgconfig(libjxl)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(OpenEXR)
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(gudev-1.0)
BuildRequires:  pkgconfig(xmu)
BuildRequires:  pkgconfig(xpm)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  bzip2-devel
BuildRequires:  ghostscript-devel
BuildRequires:  libmng-devel
BuildRequires:  libwmf-devel
BuildRequires:  cfitsio-devel
# the Python plug-ins import GTK 3, GIMP, GEGL ... through PyGObject
# GIMP's icons are SVG: Qt's SVG image plugin
Requires:       qt6-qtsvg
Requires:       python3-gobject
Requires:       python3-cairo
Requires:       glib-networking
Requires:       iso-codes
Provides:       gimp = %{version}-%{release}
Conflicts:      gimp
Conflicts:      gimp-libs

%description
GIMP is an advanced picture editor. This package builds its unmodified
GTK 3 source against GTK made Qt: GIMP runs as a Qt application, without
GTK. Its libraries, plug-ins (Python ones included) and data come with it.

%prep
%setup -q -n gimp-%{version}
patch -p1 < %{SOURCE1}

%build
# --shared: GIMP's plug-ins are programs of their own that call GTK, and
# libgimpui links it; gtk-made-qt-env also points GObject introspection at
# GTK made Qt's GIR files for libgimpui's typelib, and puts its own -L in
# front of LDFLAGS
export CFLAGS="%{optflags}" CXXFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
eval "$(gtk-made-qt-env --shared)"
meson setup build --prefix=%{_prefix} --libdir=%{_libdir} --libexecdir=%{_libexecdir} \
  --sysconfdir=%{_sysconfdir} --mandir=%{_mandir} --buildtype=plain -Db_lto=false \
  -Dcheck-update=no -Dbug-report-url=https://github.com/staalmannen/qtify/issues \
  -Dappdata-test=disabled -Dheadless-tests=disabled -Dgi-docgen=disabled \
  -Djavascript=disabled -Dvala=disabled -Dlua=false
meson compile -C build %{?_smp_mflags}

%install
DESTDIR=%{buildroot} meson install -C build --no-rebuild
# no headers, pkg-config files or gimptool: the development files would
# need GTK made Qt's headers to be of use
rm -rf %{buildroot}%{_includedir} %{buildroot}%{_libdir}/pkgconfig %{buildroot}%{_datadir}/gir-1.0
rm -f %{buildroot}%{_libdir}/*.so %{buildroot}%{_bindir}/gimptool* %{buildroot}%{_mandir}/man1/gimptool*
# GIMP itself is started through a wrapper that puts GTK made Qt's
# typelibs first: its Python plug-ins import GTK 3 through them
install -d %{buildroot}%{_libdir}/gimp-qtify
mv %{buildroot}%{_bindir}/gimp-3.2 %{buildroot}%{_libdir}/gimp-qtify/gimp-3.2
cat > %{buildroot}%{_bindir}/gimp-3.2 <<SH
#!/bin/sh
# KIMP: GIMP's Python plug-ins use GTK 3 through GObject introspection;
# GTK made Qt's typelibs come first, so they get the GTK GIMP runs on
GI_TYPELIB_PATH="%{_libdir}/gtk-made-qt-girepository-1.0\${GI_TYPELIB_PATH:+:\$GI_TYPELIB_PATH}"
export GI_TYPELIB_PATH
exec %{_libdir}/gimp-qtify/gimp-3.2 "\$@"
SH
chmod 755 %{buildroot}%{_bindir}/gimp-3.2

%check
# upstream's tests need X and mutter; instead GIMP is started headless from
# a temporary install, on a fresh profile, until the welcome dialog and the
# main window are up (babl and GEGL would look for their modules next to
# that install's program: they are pointed at the system's)
root=$PWD/check-root home=$PWD/check-home
rm -rf "$root" "$home"
DESTDIR="$root" meson install -C build --no-rebuild --quiet
mkdir -p "$home"
env LD_LIBRARY_PATH="$root%{_libdir}" BABL_PATH=%{_libdir}/babl-0.1 GEGL_PATH=%{_libdir}/gegl-0.4 \
  GI_TYPELIB_PATH="%{_libdir}/gtk-made-qt-girepository-1.0:$root%{_libdir}/girepository-1.0" \
  GIMP3_DATADIR="$root%{_datadir}/gimp/3.0" GIMP3_SYSCONFDIR="$root%{_sysconfdir}/gimp/3.0" \
  GIMP3_PLUGINDIR="$root%{_libdir}/gimp/3.0" \
  GIMP3_DIRECTORY="$home/cfg" XDG_CACHE_HOME="$home/cache" QT_QPA_PLATFORM=offscreen \
  GTKQT_SCRIPT="wait 20000; shot $home/check.png; quit" \
  "$root%{_bindir}/gimp-3.2" --no-splash --no-fonts
test -s "$home/check-1.png"

%files
%license COPYING
%doc NEWS README
%{_bindir}/gimp*
%{_libdir}/gimp-qtify/
%{_libdir}/gimp/
%{_libdir}/libgimp*-3.0.so.*
%{_libdir}/girepository-1.0/Gimp-3.0.typelib
%{_libdir}/girepository-1.0/GimpUi-3.0.typelib
%{_libexecdir}/gimp-debug-tool*
%{_sysconfdir}/gimp/
%{_datadir}/gimp/
%{_datadir}/applications/gimp.desktop
%{_datadir}/icons/hicolor/*/apps/gimp.*
%{_datadir}/metainfo/org.gimp.GIMP.appdata.xml
%{_datadir}/locale/*/LC_MESSAGES/gimp30*.mo
%{_mandir}/man1/gimp*
%{_mandir}/man5/gimprc*

%changelog
* Thu Dec 24 2026 staalmannen <staal1978@gmail.com> - 3.2.8-1
- KIMP: GIMP 3.2.8 built against GTK made Qt
