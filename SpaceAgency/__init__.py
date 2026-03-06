import pymysql
import os

if not os.environ.get('DJANGO_AUTORELOAD'):

    try:
        from .settings import DATABASES

        db_config = DATABASES['default']

        connection = pymysql.connect(host=db_config['HOST'],
                                     user=db_config['USER'],
                                     password=db_config['PASSWORD'],
                                     port = int(db_config['PORT']))

        cursor = connection.cursor()
        cursor.execute(f'CREATE DATABASE IF NOT EXISTS {db_config["NAME"]}')

        cursor.close()
        connection.close()

    except Exception as e:
        print(f'Ошибка: {e}')

pymysql.install_as_MySQLdb()