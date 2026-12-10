#!/bin/sh
# Test a fresh installed wheel while sharing image dependencies.
set -eu

build_dir=$(mktemp -d)
trap 'rm -rf -- "$build_dir"' EXIT
mkdir "$build_dir/source" "$build_dir/wheels"
cp -R pyproject.toml src "$build_dir/source/"
python -m pip wheel --no-deps --no-build-isolation \
    --wheel-dir "$build_dir/wheels" "$build_dir/source"
python -m venv --without-pip --system-site-packages "$build_dir/venv"
test_python="$build_dir/venv/bin/python"
python -m pip --python "$test_python" install --no-deps "$build_dir"/wheels/*.whl
"$test_python" -I -m pytest "$@"
