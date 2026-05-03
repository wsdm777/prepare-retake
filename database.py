import pymysql


def get_db():
    return pymysql.connect(
        user="root",
        host="localhost",
        database="prepare",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )
