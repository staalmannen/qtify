# RPM spec for Fedora and openSUSE.
# Build: rpmbuild -ba --define "_sourcedir $PWD" --undefine=_disable_source_fetch xwatch-qtify.spec

Name:           xwatch-qtify
Version:        2.11
Release:        1%{?dist}
Summary:        xwatch, a log file watcher, an XForms program built on Qt
License:        GPL-2.0-or-later
URL:            https://packages.debian.org/sid/xwatch
# Debian's copy of the release (upstream is gone), and Debian's patches
Source0:        https://deb.debian.org/debian/pool/main/x/xwatch/xwatch_2.11.orig.tar.gz
Source1:        https://deb.debian.org/debian/pool/main/x/xwatch/xwatch_2.11-17.debian.tar.xz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  patch
BuildRequires:  motif-on-qt-devel
Provides:       xwatch = %{version}-%{release}
Conflicts:      xwatch

%description
xwatch shows the lines added to log files in a window as they come,
in colours chosen by what the lines say.

Built from the unmodified source (with Debian's patches) against
the XForms library of Motif on Qt: it runs as a Qt application (X11 or
Wayland) without libforms or libX11.

%prep
%setup -q -n xwatch-2.11 -a 1
for p in $(grep -v '^#' debian/patches/series); do patch -p1 -i debian/patches/$p; done

%build
export CFLAGS="%{optflags}" LDFLAGS="%{?build_ldflags}"
# Motif on Qt's -lforms, -lX11 and fdesign
eval "$(motif-on-qt-env)"
cd src && make final CC="${CC:-cc}" STDCFLAGS="-c $CFLAGS $CPPFLAGS -DMAXCMDLINE=1024" STDLFLAGS="$LDFLAGS"

%check
printf "Dec 23 09:00:00 host test: started\n" > test.log && QT_QPA_PLATFORM=offscreen MOTIFQT_AUTOQUIT=1500 ./src/xwatch -colorstring red:started test.log

%install
install -Dm755 src/xwatch %{buildroot}%{_bindir}/xwatch
install -Dm644 doc/xwatch.man %{buildroot}%{_mandir}/man1/xwatch.1
install -Dm644 debian/rgb.txt %{buildroot}/usr/share/xwatch/rgb.txt

%files
%license GPL
%doc xwatch.README ChangeLog
%{_bindir}/xwatch
%{_mandir}/man1/xwatch.1*
/usr/share/xwatch/

%changelog
* Wed Dec 23 2026 staalmannen <staal1978@gmail.com> - 2.11-1
- xwatch 2.11 built against the XForms library of Motif on Qt
