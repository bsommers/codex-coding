#!/bin/sh
# Install a prebuilt wheel into a dedicated, shared POSIX environment.
set -eu
umask 022
wheel=${1:?usage: install-system.sh WHEEL [ABSOLUTE_PREFIX]}
prefix=${2:-/usr/local}
python=${PYTHON:-python3}
case "$prefix" in /*) ;; *) echo "Use an absolute prefix" >&2; exit 2 ;; esac
case "${wheel##*/}" in codex_harness-*.whl) ;; *) echo "Expected a codex_harness wheel" >&2; exit 2 ;; esac
test -f "$wheel" || { echo "Wheel missing: $wheel" >&2; exit 2; }
"$python" -I -c 'import sys; sys.exit(0 if sys.version_info >= (3,11) else "Python 3.11+ required")'
envdir="$prefix/lib/codex-harness"
link="$prefix/bin/codex-harness"
target="$envdir/bin/codex-harness"
if [ -L "$envdir" ] || { [ -e "$envdir" ] && [ ! -f "$envdir/.harness-install" ]; }; then
    echo "Refusing to replace $envdir" >&2
    exit 1
fi
if [ -e "$link" ] || [ -L "$link" ]; then
    if [ "$(readlink "$link" || true)" != "$target" ]; then
        echo "Refusing to replace $link" >&2
        exit 1
    fi
fi
mkdir -p "$prefix/bin" "$prefix/lib"
if [ ! -d "$envdir" ]; then
    mkdir "$envdir"
    touch "$envdir/.harness-install"
fi
if [ ! -x "$envdir/bin/python" ] || [ ! -x "$envdir/bin/pip" ]; then
    "$python" -I -m venv "$envdir"
fi
"$envdir/bin/python" -I -m pip --isolated install --no-index --no-deps --force-reinstall "$wheel"
"$target" --help >/dev/null
if [ ! -L "$link" ]; then ln -s "$target" "$link"; fi
printf 'Installed %s\n' "$link"
