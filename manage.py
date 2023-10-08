#!/usr/bin/env python
import os


os.environ["DJANGO_SETTINGS_MODULE"] = "test_settings"
from django.core import management


import utils.transport
import utils.session
if __name__ == "__main__":
    management.execute_from_command_line()
