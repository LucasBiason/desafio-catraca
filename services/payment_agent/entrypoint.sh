#!/bin/sh
set -eu

mode="${1:-prod}"
if [ "$#" -gt 0 ]; then
    shift
fi

case "$mode" in
    prod) exec python -u worker.py "$@" ;;
    gates) exec python -m unittest discover -s tests -v "$@" ;;
    *) printf '%s\n' 'Uso: entrypoint.sh {prod|gates}' >&2; exit 2 ;;
esac
