# atelier-toolbox

![GitHub Workflow Status](https://img.shields.io/github/actions/workflow/status/mihaichris/atelier-toolbox/build.yml)
![GitHub Workflow Status](https://img.shields.io/github/actions/workflow/status/mihaichris/atelier-toolbox/test.yml?label=test)
[![Issues](https://img.shields.io/github/issues/mihaichris/atelier-toolbox)](https://github.com/mihaichris/atelier-toolbox/issues)
[![License](https://img.shields.io/github/license/mihaichris/atelier-toolbox)](https://github.com/mihaichris/atelier-toolbox/blob/main/LICENSE)
[![Version](https://img.shields.io/github/v/tag/mihaichris/atelier-toolbox)](https://github.com/mihaichris/atelier-toolbox/blob/main/LICENSE)
[![Python Version](https://img.shields.io/pypi/pyversions/atelier-toolbox)](https://pypi.org/project/atelier-toolbox/)

## Description

Python command-line tools for file hashing, downloads and working-hours reports.

## Installation

You can install the Toolbox from [PyPI](https://pypi.org/):

```bash
python -m pip install atelier-toolbox
```
The package is supported on Python 3.10 and above.


## How to use

Run `toolbox --help` to see every command, or add `--help` to any command for its options.

```bash
# Hash one or more files (sha512 by default, also sha256 and md5)
toolbox hash files --file report.csv --algorithm sha256

# Download a file, or resume a download that stopped
toolbox dw url https://example.com/archive.zip
toolbox dw url https://example.com/archive.zip --resume

# Working hours and working days in the current month
toolbox business working-hours --this-month
toolbox business working-days --this-month
```

## CHANGELOG
 Please refer to [CHANGELOG.md](https://github.com/mihaichris/atelier-toolbox/blob/main/CHANGELOG.md)

## License
[MIT](https://opensource.org/licenses/MIT)
