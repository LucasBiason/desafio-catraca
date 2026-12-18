#!/bin/sh
set -eu

mode="${1:-prod}"
if [ "$#" -gt 0 ]; then
    shift
fi

case "$mode" in
    prod)
        exec uvicorn catraca.app:app --host 0.0.0.0 --port 8000 --no-access-log "$@"
        ;;
    initialize)
        exec python -m catraca.bootstrap "$@"
        ;;
    gates)
        ruff check .
        ruff format --check .
        exec python -m pytest -q -p no:cacheprovider "$@"
        ;;
    *)
        printf '%s\n' 'Uso: entrypoint.sh {prod|initialize|gates}' >&2
        exit 2
        ;;
esac
