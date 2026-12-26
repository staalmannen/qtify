# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --undefine=_disable_source_fetch dillo-qtify.spec

Name:           dillo-qtify
Version:        3.3.0
Release:        1%{?dist}
Summary:        Dillo web browser, an FLTK program built on Qt
License:        GPL-3.0-or-later
URL:            https://dillo-browser.org/
Source0:        https://dillo-browser.org/release/%{version}/dillo-%{version}.tar.gz

BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  fltk-made-qt-devel
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libbrotlidec)
# the check starts Dillo, which needs a font (a clean build root has none)
%if 0%{?suse_version}
BuildRequires:  dejavu-fonts
%else
BuildRequires:  dejavu-sans-fonts
%endif
Requires:       wget
Provides:       dillo = %{version}-%{release}
Conflicts:      dillo

%description
Dillo is a small and fast graphical web browser, with tabs, cookies,
HTTPS, and PNG, JPEG, GIF, SVG and WebP images.

Built from the unmodified source against FLTK on Qt (fltk-made-qt, the
genuine FLTK 1.3 on Motif on Qt's Xlib): it runs as a Qt application (X11
or Wayland) without libfltk or libX11, with Qt's menus, dialogs and look.

%prep
%autosetup -n dillo-%{version}

%build
# FLTK on Qt: fltk-config, -lfltk and -lX11 from fltk-made-qt and motif-on-qt
export CFLAGS="%{optflags}" CXXFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
eval "$(fltk-made-qt-env)"
./configure --prefix=%{_prefix} --sysconfdir=%{_sysconfdir} --libdir=%{_libdir}
%make_build

%check
mkdir -p home
HOME=$PWD/home QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=1500 ./src/dillo

%install
%make_install

%files
%license COPYING
%doc AUTHORS ChangeLog README.md
%{_bindir}/dillo
%{_bindir}/dillo-install-hyphenation
%{_bindir}/dilloc
%{_bindir}/dpid
%{_bindir}/dpidc
%{_libdir}/dillo/
%dir %{_sysconfdir}/dillo
%config(noreplace) %{_sysconfdir}/dillo/*
%{_datadir}/applications/dillo.desktop
%{_datadir}/icons/hicolor/*/apps/dillo.png
%{_docdir}/dillo/user_help.html
%{_mandir}/man1/dillo.1*

%changelog
* Sat Dec 26 2026 staalmannen <staal1978@gmail.com> - 3.3.0-1
- Dillo 3.3.0 built against FLTK on Qt (fltk-made-qt)
