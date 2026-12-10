import config
from interfaces import CLI

CLI.menu() if config.INTERFACE == "CLI" else print("Choose INTARFACE='CLI' in config.py")