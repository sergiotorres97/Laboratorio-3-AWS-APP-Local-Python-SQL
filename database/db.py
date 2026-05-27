import pymysql

def get_connection():

    connection = pymysql.connect(
        host='labmysql.crawe6ky2jr2.us-east-2.rds.amazonaws.com',
        user='admin',
        password='LabUsac2026!',
        database='lab',
        port=3306
    )

    return connection