#!/usr/bin/env bash
# GitHub Actions: sunucuya SSH bağlantısını hazırlar ("homerum-vps" takma adı).
# Girdi (ortam): VPS_HOST, VPS_USER, VPS_PORT, SSH_KEY, isteğe bağlı HOST_KEY
set -euo pipefail
: "${VPS_HOST:?VPS_HOST secret'ı girilmemiş}"
: "${SSH_KEY:?VPS_SSH_KEY secret'ı girilmemiş}"

mkdir -p ~/.ssh
chmod 700 ~/.ssh
printf '%s\n' "$SSH_KEY" > ~/.ssh/homerum_vps
chmod 600 ~/.ssh/homerum_vps

if [ -n "${HOST_KEY:-}" ]; then
    # Sabitlenmiş sunucu anahtarı (en güvenlisi)
    printf '%s\n' "$HOST_KEY" > ~/.ssh/known_hosts
else
    ssh-keyscan -p "$VPS_PORT" -T 15 "$VPS_HOST" > ~/.ssh/known_hosts 2>/dev/null
    echo "::notice::VPS_HOST_KEY secret'ı yok; sunucu anahtarı bağlantı anında öğrenildi."
fi

cat > ~/.ssh/config <<EOF
Host homerum-vps
  HostName $VPS_HOST
  User $VPS_USER
  Port $VPS_PORT
  IdentityFile ~/.ssh/homerum_vps
  IdentitiesOnly yes
  StrictHostKeyChecking yes
  ServerAliveInterval 30
EOF

if [ "$VPS_USER" = "root" ]; then
    echo "SUDO=" >> "$GITHUB_ENV"
else
    echo "SUDO=sudo" >> "$GITHUB_ENV"
fi

ssh homerum-vps 'echo "SSH bağlantısı tamam: $(hostname)"'
