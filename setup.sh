#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

if ! python -m pip --version >/dev/null 2>&1; then
    echo "pip no está instalado; instalando python-pip con pacman..."
    if (( EUID == 0 )); then
        pacman -S --needed --noconfirm python-pip
    else
        sudo pacman -S --needed --noconfirm python-pip
    fi
fi

if [[ ! -x .venv/bin/python ]]; then
    python -m venv .venv
fi

.venv/bin/python -m pip install -r requirements.txt
PIPENV_IGNORE_VIRTUALENVS=1 PIPENV_VENV_IN_PROJECT=1 .venv/bin/python -m pipenv sync --dev
