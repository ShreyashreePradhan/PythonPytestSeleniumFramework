from configparser import ConfigParser
from logging import config


def read_config(key,value):
    config = ConfigParser()
    config.read('/Users/shreya/Desktop/PYTHON/configuration/config.ini')
    return config.get(key,value)