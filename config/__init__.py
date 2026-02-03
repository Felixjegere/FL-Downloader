import pymysql

# 1. Mock the MySQLdb module
pymysql.install_as_MySQLdb()

# 2. Spoof the version info to satisfy Django's requirements
# This tricks Django into thinking mysqlclient 2.2.1 is installed
pymysql.version_info = (2, 2, 7, "final", 0)
