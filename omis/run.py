#!/usr/bin/env python3
"""Запуск приложения «Умный домашний ассистент»."""

from __future__ import annotations

import sys

from assistant.entrypoint import ПриложениеАссистента


def main() -> int:
    приложение = ПриложениеАссистента()
    приложение.main(sys.argv[1:])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
