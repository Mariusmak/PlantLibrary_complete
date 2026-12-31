"""Isolation for the audit's screenshot scripts: scratch app data, no screen, no network,
no credential store of the operator's. Import before anything from ``app``."""
from __future__ import annotations

import os
import sys
from pathlib import Path

SCRATCH = Path(__file__).resolve().parent
PYAPP = Path("G:/Programmierung/PlantLibrary/PlantLibrary_PyApp")
NETWORK_ATTEMPTS: list[str] = []


def isolate(app_data: Path) -> None:
    app_data = app_data.resolve()
    if SCRATCH not in app_data.parents:
        raise SystemExit(f"refusing app data outside the scratch folder: {app_data}")
    app_data.mkdir(parents=True, exist_ok=True)
    os.environ["PLANT_LIBRARY_APP_DATA"] = str(app_data)
    os.environ["PLANT_LIBRARY_OFFLINE"] = "1"
    os.environ["QT_QPA_PLATFORM"] = "offscreen:configfile=screen.json"  # a 1920x1080 screen; relative: a drive colon would split the option
    os.chdir(SCRATCH)
    os.environ["QT_QPA_FONTDIR"] = "C:/Windows/Fonts"  # offscreen ships no fonts
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(PYAPP))
    import socket
    import webbrowser

    import keyring
    from keyring.backend import KeyringBackend

    class MemoryKeyring(KeyringBackend):
        priority = 1

        def __init__(self) -> None:
            super().__init__()
            self.values: dict[tuple[str, str], str] = {}

        def get_password(self, service, username):
            return self.values.get((service, username))

        def set_password(self, service, username, password):
            self.values[(service, username)] = password

        def delete_password(self, service, username):
            self.values.pop((service, username), None)

    keyring.set_keyring(MemoryKeyring())

    def refuse(*args, **_kwargs):
        NETWORK_ATTEMPTS.append(repr(args)[:200])
        raise OSError("network is off for the screenshot run")

    socket.create_connection = refuse
    socket.getaddrinfo = refuse
    webbrowser.open = refuse

    from app import config
    from app.constants import OFFLINE_MODE_ENV_VAR

    assert os.environ.get(OFFLINE_MODE_ENV_VAR) == "1"
    assert str(Path(config.__file__).resolve()).lower().startswith(str(PYAPP.resolve()).lower())
    for path in (config.DB_PATH, config.IMAGES_PATH, config.LOGS_PATH):
        if app_data not in path.resolve().parents:
            raise SystemExit(f"app resolved {path} outside {app_data}: aborting")
    print("db:", config.DB_PATH.resolve())
