#!/usr/bin/env bash
# GitHub Actions: sitenin GitHub Secrets'taki ayarlarını sunucuya yazar
# (/srv/homerum/shared/github.env). Değerler SSH girdisinden gider; günlüğe yazılmaz.
set -euo pipefail
SUDO=${SUDO:-}
KEYS="ADMIN_EMAIL EMAIL_HOST EMAIL_PORT EMAIL_HOST_USER EMAIL_HOST_PASSWORD DEFAULT_FROM_EMAIL DJANGO_ADMIN_URL TURNSTILE_SITE_KEY TURNSTILE_SECRET_KEY"

render() {
    local key value
    for key in $KEYS; do
        value="${!key:-}"
        if [ -n "$value" ]; then
            # Çift tırnak içinde; \ ve " kaçışlı (python-dotenv ve systemd ikisi de okur)
            value=${value//\\/\\\\}
            value=${value//\"/\\\"}
            printf '%s="%s"\n' "$key" "$value"
        fi
    done
}

render | ssh homerum-vps "$SUDO mkdir -p /srv/homerum/shared && $SUDO tee /srv/homerum/shared/github.env >/dev/null && $SUDO chmod 600 /srv/homerum/shared/github.env"
echo "GitHub Secrets sunucuya yazıldı ($(render | wc -l) değer; değerler gösterilmez)."
