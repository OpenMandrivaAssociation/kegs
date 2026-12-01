Name:         kegs
License:      GPLv2
Group:        Emulators
Autoreqprov:  on
Version:      1.05
Release:      1
Summary:      Apple IIgs emulator
URL:          https://kegs.sourceforge.net/
Source:       https://downloads.sourceforge.net/project/kegs/kegs.%{version}/kegs.%{version}.tar.gz
Patch0:       kegs.0.91.dif
Patch1:       kegs-0.91-joystickpath.patch
Patch2:       kegs-0.91-crosscompile.patch
BuildRequires:	make
BuildRequires:	pkgconfig(x11)
BuildRequires:	pkgconfig(xext)

%description
Requires ROM and disk images to work.

%prep
%setup -q -n %name.%version
%patch 0 -p0
%patch 1 -p1 -b .jspath~
%patch 2 -p1 -b .cross~

%build
# build section
cd src
rm -f vars
cat <<EOT >vars
TARGET = xkegs
OBJECTS1 = xdriver.o
CCOPTS = $RPM_OPT_FLAGS
%ifarch %{ix86} %{x86_64} %{arm} aarch64 %{riscv}
OPTS = -DKEGS_LITTLE_ENDIAN -DNDEBUG
%else
OPTS = -DNDEBUG
%endif
SUFFIX =
NAME = xkegs
LDFLAGS =
LDOPTS =
LD = \$(CC)
EXTRA_LIBS = -lXext
EXTRA_SPECIALS =

AS = \$(CC)
PERL = perl

XOPTS =
EOT

make %{?jobs:-j%jobs} CC=%__cc


%install
# install section
install -D -m 755 xkegs $RPM_BUILD_ROOT/%{_bindir}/xkegs
install -D -m 644 config.kegs $RPM_BUILD_ROOT/%{_datadir}/%{name}/config.kegs
chmod 755 $RPM_BUILD_ROOT%{_bindir}/xkegs

%files
%defattr(-,root,root)
# %{_docdir}/%{name}/*.txt
# %{_bindir}/kegs
%{_bindir}/xkegs
%{_datadir}/%{name}/config.kegs
# %{_sysconfdir}/default.config.kegs
