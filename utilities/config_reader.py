"""Reads framework settings from config/config.ini."""
import configparser
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
_parser = configparser.ConfigParser()
_parser.read(ROOT_DIR / "config" / "config.ini")


class ConfigReader:
    @staticmethod
    def base_url() -> str:
        return _parser.get("app", "base_url")

    @staticmethod
    def api_base_url() -> str:
        return _parser.get("app", "api_base_url")

    @staticmethod
    def browser() -> str:
        return _parser.get("browser", "name", fallback="chrome")

    @staticmethod
    def headless() -> bool:
        return _parser.getboolean("browser", "headless", fallback=False)

    @staticmethod
    def explicit_wait() -> int:
        return _parser.getint("browser", "explicit_wait", fallback=15)

    @staticmethod
    def page_load_timeout() -> int:
        return _parser.getint("browser", "page_load_timeout", fallback=45)
