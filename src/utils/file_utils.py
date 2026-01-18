import configparser

def property_file_reader(path: str ):
    config = configparser.ConfigParser()
    config.read(path)
    return config
