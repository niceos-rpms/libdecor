Name:           libdecor
Version:        0.2.5
Release:        1%{?dist}
Summary:        Wayland client-side decoration library
Summary(ru):    Библиотека клиентских декораций для Wayland

License:        MIT
URL:            https://gitlab.freedesktop.org/libdecor/libdecor
Source0:        %{url}/-/releases/%{version}/downloads/libdecor-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconfig

BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(xkbcommon)

%description
libdecor provides a small helper library that enables client-side window decorations for Wayland clients.

%description -l ru
libdecor — небольшая вспомогательная библиотека, предоставляющая клиентские декорации (client-side decoration) для Wayland-клиентов.

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы для разработки с %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains libraries and header files for developing applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит библиотеки и заголовочные файлы для разработки приложений, использующих %{name}.

%prep
%autosetup -p1

%build
%meson -Ddemo=false
%meson_build

%install
%meson_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc README.md
%{_libdir}/libdecor-0.so.0*
%{_libdir}/libdecor/plugins-1/libdecor-cairo.so
%{_libdir}/libdecor/plugins-1/libdecor-gtk.so

%files devel
%{_includedir}/libdecor-0/
%{_libdir}/libdecor-0.so
%{_libdir}/pkgconfig/libdecor-0.pc


%changelog
* Sat Jan 31 2026 NiceOS Team <niceos@ncsgp.ru> - 0.2.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
