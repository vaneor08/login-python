class config():
    secret_key = 'secret'

class developmentconfig(config):
    DEBUG = True
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_DB = 'constructigest'

config = {
    'development': developmentconfig
}