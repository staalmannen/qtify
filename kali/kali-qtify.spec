# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --define "_sourcedir $PWD" --undefine=_disable_source_fetch kali-qtify.spec

Name:           kali-qtify
Version:        3.1
Release:        1%{?dist}
Summary:        Kali, draws patterns with crystal symmetries, an XForms program built on Qt
License:        GPL-2.0-or-later AND LicenseRef-Kali
URL:            https://packages.debian.org/sid/kali
# Debian's copy of the release (upstream is gone), and Debian's patches
Source0:        https://deb.debian.org/debian/pool/main/k/kali/kali_3.1+dfsg.orig.tar.xz
Source1:        https://deb.debian.org/debian/pool/main/k/kali/kali_3.1+dfsg-4.debian.tar.xz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  patch
BuildRequires:  motif-on-qt-devel
Provides:       kali = %{version}-%{release}
Conflicts:      kali

%description
Kali draws patterns with the symmetries of the 17 wallpaper groups and
the 7 frieze groups, and prints them as PostScript.

Built from the unmodified source (with Debian's patches) against
the XForms library of Motif on Qt: it runs as a Qt application (X11 or
Wayland) without libforms or libX11.

%prep
%setup -q -n kali-3.1 -a 1
for p in $(grep -v '^#' debian/patches/series); do patch -p1 -i debian/patches/$p; done

%build
export CFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
# Motif on Qt's -lforms, -lX11 and fdesign
eval "$(motif-on-qt-env)"
make CC="${CC:-cc}" FORMSINCL= FORMSLIB=-lforms COPTS="$CPPFLAGS $CFLAGS" LDFLAGS="$LDFLAGS"

%check
QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=10000 MOTIFQT_SCRIPT="wait 500; click Quit" ./kali

%install
install -Dm755 kali %{buildroot}%{_bindir}/kali
install -Dm755 kaliprint %{buildroot}%{_bindir}/kaliprint
install -Dm644 debian/kali.1 %{buildroot}%{_mandir}/man1/kali.1
ln -s kali.1 %{buildroot}%{_mandir}/man1/kaliprint.1

%files
%license README
%doc README HELP
%{_bindir}/kali
%{_bindir}/kaliprint
%{_mandir}/man1/kali.1*
%{_mandir}/man1/kaliprint.1*

%changelog
* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 3.1-1
- kali 3.1 built against the XForms library of Motif on Qt
