Name:           perl-RRD-Simple
Version:        1.44
Release:        1%{?dist}
Summary:        Simple interface to create and store data in RRD files
Summary(ru):    Простой интерфейс к RRDTool для хранения данных

License:        Apache-2.0
URL:            https://metacpan.org/release/RRD-Simple
Source0:        https://cpan.metacpan.org/authors/id/N/NI/NICOLAW/RRD-Simple-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make

BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(Module::Build)

BuildRequires:  perl(Carp)
BuildRequires:  perl(Data::Dumper)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(File::Basename)
BuildRequires:  perl(File::Copy)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(File::Temp)
BuildRequires:  perl(lib)
BuildRequires:  perl(POSIX)
BuildRequires:  perl(RRDs)
BuildRequires:  perl(Test::More)

Requires:       perl(Data::Dumper)
Requires:       perl(File::Copy)
Requires:       perl(File::Temp)
Requires:       perl(RRDs)

# RU: Опциональная зависимость, ломающая тесты (не включаем, чтобы не менять конфликты).
# EN: Optional dependency that breaks tests (kept disabled to avoid changing conflicts).
# BuildConflicts: perl(Test::Deep)

%{?perl_default_filter}

%description
RRD::Simple provides a simple interface to the RRDs module from RRDtool. It creates
RRD files with sensible default RRA definitions and allows dynamically adding
new data sources, making it suitable for quick and simple time-series storage.

%description -l ru
RRD::Simple предоставляет простой интерфейс к модулю RRDs из RRDtool. Модуль создаёт
RRD-файлы с разумными настройками архивов по умолчанию и позволяет динамически
добавлять новые источники данных, что удобно для быстрого хранения временных рядов.

%prep
%setup -q -n RRD-Simple-%{version}

%build
# RU: Отключаем сетевую активность тестов.
# EN: Disable any network activity in tests.
AUTOMATED_TESTING=1 %{__perl} Build.PL --installdirs=vendor
./Build

%install
./Build install --destdir=%{buildroot} --create_packlist=0

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
LC_ALL=C ./Build test

%files -f %{name}.files
%license LICENSE NOTICE
%doc Changes README examples/

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.44-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
