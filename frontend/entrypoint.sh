#!/bin/sh
set -eu

mode="${1:-prod}"
if [ "$#" -gt 0 ]; then
    shift
fi

case "$mode" in
    prod)
        BACKEND_ADDRESS="${BACKEND_ADDRESS:-host.docker.internal:8000}"
        if ! printf '%s\n' "$BACKEND_ADDRESS" | awk -F: '
            NR == 1 && NF == 2 && $1 ~ /^[A-Za-z0-9][A-Za-z0-9.-]*$/ &&
                $2 ~ /^[0-9]+$/ && length($2) <= 5 && $2 >= 1 && $2 <= 65535 {
                valid = 1
            }
            END { exit !(NR == 1 && valid) }
        '; then
            printf '%s\n' 'BACKEND_ADDRESS deve conter host e porta válidos.' >&2
            exit 2
        fi

        # O host-gateway é resolvido pelo /etc/hosts. No cluster, use o DNS do Docker.
        case "${BACKEND_ADDRESS%:*}" in
            host.docker.internal|localhost) BACKEND_RESOLVE="" ;;
            *) BACKEND_RESOLVE="resolve" ;;
        esac
        export BACKEND_ADDRESS BACKEND_RESOLVE
        envsubst '${BACKEND_ADDRESS} ${BACKEND_RESOLVE}' \
            < /etc/nginx/catraca.conf.template > /etc/nginx/conf.d/default.conf
        exec nginx -g 'daemon off;' "$@"
        ;;
    gates)
        exec npm run checks "$@"
        ;;
    *)
        printf '%s\n' 'Uso: entrypoint.sh {prod|gates}' >&2
        exit 2
        ;;
esac
