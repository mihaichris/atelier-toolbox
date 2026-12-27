# Toolbox Change Log

## 1.1.3 - 2026-12-27

### Added

- Nothing.

### Changed

- `dw url` returns exit code 1 if a file was not downloaded completely. In a batch, the other files are still downloaded.

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- `dw url` reported success when the connection closed before the end of the file.
- `dw url --batch` failed on blank lines, such as the one at the end of most text files.
- `dw url --echo` did not print the path of the downloaded file.

## 1.1.2 - 2026-12-27

### Added

- Tests that every command shows its help and that files can be hashed.

### Changed

- pytest and pylint are now development dependencies, so users no longer install them.

### Deprecated

- Nothing.

### Removed

- The `pdf` command, which had no subcommands.

### Fixed

- Commands failed after a new install, because typer 0.6 does not work with click 8.2 or newer.
- `dw url --force` added the download to the end of the existing file instead of replacing it.
- `dw url --resume` damaged files that were already complete, files from servers that cannot resume, and the next files of a batch.
- `dw url` crashed when its output was not a terminal, for example in a script.
- `hash files` cut long hashes.

## 1.1.1 - 2023-11-05

### Added

- Nothing.

### Changed

- Nothing

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- [#62](https://github.com/mihaichris/atelier-toolbox/pull/62) Fix deploy for windows.

## 1.1.0 - 2023-11-05

### Added

- Nothing.

### Changed

- Nothing

### Deprecated

- Nothing.

### Removed

- [#61](https://github.com/mihaichris/atelier-toolbox/pull/61) Remove force installation for charset normalizer lower version

### Fixed

- Nothing.

## 1.0.8 - 2023-10-04

### Added

- Nothing.

### Changed

- Nothing

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- [#60](https://github.com/mihaichris/atelier-toolbox/pull/60) Bump pillow from 9.4.0 to 10.0.1

## 1.0.7 - 2023-09-21

### Added

- Nothing.

### Changed

- Nothing

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- [#59](https://github.com/mihaichris/atelier-toolbox/pull/59) Bump cryptography from 41.0.3 to 41.0.4

## 1.0.6 - 2023-08-28

### Added

- Nothing.

### Changed

- Nothing

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- [#58](https://github.com/mihaichris/atelier-toolbox/pull/58) Bump pygments from 2.14.0 to 2.15.0
- [#57](https://github.com/mihaichris/atelier-toolbox/pull/57) Bump cryptography from 41.0.2 to 41.0.3

## 1.0.5 - 2023-08-28

### Added

- Nothing.

### Changed

- Nothing

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- [#56](https://github.com/mihaichris/atelier-toolbox/pull/56) Bump reportlab from 3.6.12 to 3.6.13

## 1.0.4 - 2023-07-15

### Added

- Nothing.

### Changed

- Nothing

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- [#54](https://github.com/mihaichris/atelier-toolbox/pull/54) Bump cryptography from 41.0.0 to 41.0.2

## 1.0.3 - 2023-06-08

### Added

- Nothing.

### Changed

- Security updates

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- Nothing.

## 1.0.2 - 2023-02-08

### Added

- Nothing.

### Changed

- [#52](https://github.com/mihaichris/atelier-toolbox/pull/52) Bump cryptography from 39.0.0 to 39.0.1

### Deprecated

- Nothing.

### Removed

- Nothing.

### Fixed

- Nothing.

## 1.0.1

### Added

- [#40](https://github.com/mihaichris/atelier-toolbox/pull/51) Add downloader cli subcommand
- [#48](https://github.com/mihaichris/atelier-toolbox/pull/50) Add pre-commit install on make install command
- [#14](https://github.com/mihaichris/atelier-toolbox/pull/49) Add hash subcommand
- [#3](https://github.com/mihaichris/atelier-toolbox/pull/46) Generate requirements.txt on commit

### Changed

- Nothing.

### Deprecated

- Nothing.

### Removed

- [#26](https://github.com/mihaichris/atelier-toolbox/pull/27) Remove upload step from build workflow

### Fixed

- [#43](https://github.com/mihaichris/atelier-toolbox/pull/44) Fix calendar working hours and days
- [#19](https://github.com/mihaichris/atelier-toolbox/pull/20) Commands names in Makefile
- [#21](https://github.com/mihaichris/atelier-toolbox/pull/22) Fixed Calendar unit tests
- [#13](https://github.com/mihaichris/atelier-toolbox/pull/18) Output style in console

## 0.3.2 - 2022-11-27

### Added

- [#24](https://github.com/mihaichris/atelier-toolbox/pull/39) Automatically publish to PyPI on new release
- Github Action to build executable file using pyinstaller. This executable will be added to future releases.
- requirements.txt file

### Changed

- workflows names

### Deprecated

- Nothing.

### Removed

- tqdm library

### Fixed

- Nothing.

## 0.2.2 - 2022-11-23

Initial development release
