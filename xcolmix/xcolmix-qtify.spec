# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --define "_sourcedir $PWD" --undefine=_disable_source_fetch xcolmix-qtify.spec

Name:           xcolmix-qtify
Version:        1.07
Release:        1%{?dist}
Summary:        xcolmix, an RGB colour mixer, an XForms program built on Qt
License:        GPL-2.0-or-later
URL:            https://packages.debian.org/sid/xcolmix
# Debian's copy of the release (upstream is gone), and Debian's patches
Source0:        https://deb.debian.org/debian/pool/main/x/xcolmix/xcolmix_1.07.orig.tar.gz
Source1:        https://deb.debian.org/debian/pool/main/x/xcolmix/xcolmix_1.07-11.debian.tar.xz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  patch
BuildRequires:  motif-on-qt-devel
Provides:       xcolmix = %{version}-%{release}
Conflicts:      xcolmix

%description
xcolmix mixes a colour from red, green and blue sliders and shows its
name and hex code; Lookup lists the named colours.

Built from the unmodified source (with Debian's patches) against
the XForms library of Motif on Qt: it runs as a Qt application (X11 or
Wayland) without libforms or libX11.

%prep
%setup -q -n xcolmix-1.07 -a 1
for p in $(grep -v '^#' debian/patches/series); do patch -p1 -i debian/patches/$p; done

%build
export CFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
# Motif on Qt's -lforms, -lX11 and fdesign
eval "$(motif-on-qt-env)"
cd src && make final CC="${CC:-cc}" STDCFLAGS="-c $CFLAGS $CPPFLAGS" STDLFLAGS="$LDFLAGS"

%check
cd src && QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=10000 MOTIFQT_SCRIPT="wait 500; click Lookup; wait 300; click Dismiss; wait 300; click Quit" ./xcolmix

%install
install -Dm755 src/xcolmix %{buildroot}%{_bindir}/xcolmix
install -Dm644 src/xcolmix.1 %{buildroot}%{_mandir}/man1/xcolmix.1

%files
%license GPL
%doc xcolmix.README ChangeLog
%{_bindir}/xcolmix
%{_mandir}/man1/xcolmix.1*

%changelog
* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 1.07-1
- xcolmix 1.07 built against the XForms library of Motif on Qt
