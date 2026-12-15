"""Validate a native Mac before consuming one pre-registered JIT credential."""
import os
import platform
import sys

from native_runner import serve_native

PROFILES = {
    'intel15': ('x86_64', '15'), 'intel26': ('x86_64', '26'),
    'arm15': ('arm64', '15'), 'arm26': ('arm64', '26'),
}


def main():
    machine, major = PROFILES[os.environ.pop('PROFILE')]
    version = platform.mac_ver()[0]
    if platform.system() != 'Darwin' or platform.machine() != machine or version.split('.')[0] != major:
        raise RuntimeError('Native host does not match profile')
    print(f'Host verified: macOS {version}, {machine}.', flush=True)
    # The macOS runner archive is pinned per CPU architecture across OS versions.
    serve_native('macos-15', 'x64' if machine == 'x86_64' else 'arm64')


if __name__ == '__main__':
    try:
        main()
    except BaseException as error:
        print(f'::error::Native runner failed ({type(error).__name__}).', file=sys.stderr)
        sys.exit(1)
