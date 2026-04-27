%bcond_with 32bit

Name:           wayland
Version:        1.24.0
Release:        1%{?dist}
Summary:        Wayland display protocol
Summary(ru):    Протокол отображения Wayland

License:        MIT
URL:            http://wayland.freedesktop.org
Source0:        https://gitlab.freedesktop.org/wayland/wayland/-/releases/%{version}/downloads/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  expat-devel
BuildRequires:  gcc
BuildRequires:  libffi-devel
BuildRequires:  libxml2-devel
BuildRequires:  make
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconfig

%description
Wayland is a protocol for a compositor-based display server intended as a modern replacement for the X Window System. This package provides the core Wayland libraries and tools.

%description -l ru
Wayland — протокол композитного дисплейного сервера, предназначенный как современная замена X Window System. Пакет предоставляет основные библиотеки и утилиты Wayland.

%package        devel
Summary:        Development files for the Wayland library
Summary(ru):    Файлы разработки для библиотеки Wayland
Requires:       libwayland-client = %{version}-%{release}
Requires:       libwayland-cursor = %{version}-%{release}
Requires:       libwayland-egl = %{version}-%{release}
Requires:       libwayland-server = %{version}-%{release}

%description -n %{name}-devel
Development files for Wayland: headers, scanner tool, pkg-config files and related build macros.

%description -l ru -n %{name}-devel
Файлы для разработки Wayland: заголовки, утилита scanner, pkg-config и вспомогательные файлы для сборки.

%package        -n libwayland-client
Summary:        Client library for the Wayland protocol
Summary(ru):    Библиотека клиента для протокола Wayland
Requires:       libffi

%description -n libwayland-client
Wayland client library providing the API for Wayland clients to communicate with a Wayland compositor.

%description -l ru -n libwayland-client
Клиентская библиотека Wayland, предоставляющая API для взаимодействия приложений с композитором Wayland.

%package        -n libwayland-cursor
Summary:        Cursor helper library for Wayland
Summary(ru):    Библиотека для работы с курсорами в Wayland
Requires:       libwayland-client = %{version}-%{release}

%description -n libwayland-cursor
Wayland cursor helper library.

%description -l ru -n libwayland-cursor
Вспомогательная библиотека для работы с курсорами в Wayland.

%package        -n libwayland-egl
Summary:        EGL helper library for Wayland
Summary(ru):    Библиотека для интеграции Wayland с EGL

%description -n libwayland-egl
EGL helper library for Wayland.

%description -l ru -n libwayland-egl
Вспомогательная библиотека для интеграции EGL с Wayland.

%package        -n libwayland-server
Summary:        Server library for the Wayland protocol
Summary(ru):    Библиотека сервера для протокола Wayland
Requires:       libffi

%description -n libwayland-server
Wayland server library used to implement Wayland compositors.

%description -l ru -n libwayland-server
Серверная библиотека Wayland, используемая для реализации композиторов Wayland.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup

%build
%meson -Ddocumentation=false
%meson_build

%if %{with 32bit}
mkdir build32
pushd build32
CC="gcc -m32" CXX="g++ -m32"         \
PKG_CONFIG_PATH=/usr/lib32/pkgconfig \
meson setup ..                       \
      --prefix=/usr                  \
      --libdir=/usr/lib32            \
      --buildtype=release 
popd
%meson32_build
%endif


%install
%meson_install
%if %{with 32bit}
%meson32_install
%endif

%ldconfig_scriptlets
%ldconfig_scriptlets -n libwayland-client
%ldconfig_scriptlets -n libwayland-cursor
%ldconfig_scriptlets -n libwayland-egl
%ldconfig_scriptlets -n libwayland-server

%check
%meson_test

%files
%license COPYING

%files -n %{name}-devel
%{_bindir}/%{name}-scanner
%{_includedir}/%{name}-*.h
%{_libdir}/pkgconfig/%{name}-*.pc
%{_libdir}/libwayland-*.so
%{_datadir}/aclocal/%{name}-scanner.m4
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/%{name}-scanner.mk
%{_datadir}/%{name}/%{name}.xml
%{_datadir}/%{name}/%{name}.dtd

%files -n libwayland-client
%license COPYING
%{_libdir}/libwayland-client.so.0*

%files -n libwayland-cursor
%license COPYING
%{_libdir}/libwayland-cursor.so.0*

%files -n libwayland-egl
%license COPYING
%{_libdir}/libwayland-egl.so.1*

%files -n libwayland-server
%license COPYING
%{_libdir}/libwayland-server.so.0*

%if %{with 32bit}
%files_32bit
%endif


%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.24.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
