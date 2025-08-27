from configparser import ConfigParser


def readConfiguration(category, key):
    config = ConfigParser()
    config.read("C:\\Users\\SATISH\\PycharmProjectOne\\HerokuappImple\\configurations\\config.ini")
    return config.get(category, key)
