# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --undefine=_disable_source_fetch xfe-qtify.spec

Name:           xfe-qtify
Version:        2.2.0
Release:        1%{?dist}
Summary:        Xfe file manager, a FOX program built on Qt
License:        GPL-2.0-or-later
URL:            http://roland65.free.fr/xfe/
Source0:        https://downloads.sourceforge.net/project/xfe/xfe/%{version}/xfe-%{version}.tar.xz

BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  gettext
BuildRequires:  fox-made-qt-devel
BuildRequires:  pkgconfig(udisks2)
BuildRequires:  pkgconfig(libnotify)
# the checks start FOX programs, which need a font (a clean build root has none)
%if 0%{?suse_version}
BuildRequires:  dejavu-fonts
%else
BuildRequires:  dejavu-sans-fonts
%endif
Provides:       xfe = %{version}-%{release}
Conflicts:      xfe

%description
Xfe (X File Explorer) is a lightweight file manager in the style of
Windows Commander or Explorer, with a text editor (xfw), an image viewer
(xfi), a package viewer (xfp) and an archive tool (xfa).

Built from the unmodified source against FOX on Qt (fox-made-qt, the
genuine FOX 1.6 on Motif on Qt's Xlib): it runs as a Qt application (X11
or Wayland) without libFOX or libX11.

%prep
%autosetup -n xfe-%{version}

%build
# FOX on Qt: fox-config, -lFOX-1.6, -lX11 and -lXft from fox-made-qt and
# motif-on-qt. xfe redefines FOX functions (foxhacks.cpp,
# moderncontrols.cpp): $FMQ_QT_FIRST_LDFLAGS allows that and links
# fox-made-qt's painting first, so Qt's looks win and xfe's other changes
# still do. No X extensions: startup notification
# needs xcb, XRandR the real client library.
export CFLAGS="%{optflags}" CXXFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
eval "$(fox-made-qt-env)"
export LDFLAGS="$LDFLAGS $FMQ_QT_FIRST_LDFLAGS"
./configure --prefix=%{_prefix} --disable-sn --without-xrandr
%make_build

%check
mkdir -p home/.config
# xfp and xfa need their installed icons, also with real FOX
for p in xfe xfw xfi; do
  HOME=$PWD/home QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=1500 ./src/$p
done

%install
%make_install
%find_lang xfe

%files -f xfe.lang
%license COPYING
%doc AUTHORS ChangeLog README
%{_bindir}/xfe
%{_bindir}/xfw
%{_bindir}/xfi
%{_bindir}/xfp
%{_bindir}/xfa
%{_bindir}/xfe-automount
%{_datadir}/xfe/
%{_datadir}/applications/xf*.desktop
%{_datadir}/icons/hicolor/*/apps/xf*
%{_mandir}/man1/xf*.1*

%changelog
* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 2.2.0-1
- Xfe 2.2.0 built against FOX on Qt (fox-made-qt)
