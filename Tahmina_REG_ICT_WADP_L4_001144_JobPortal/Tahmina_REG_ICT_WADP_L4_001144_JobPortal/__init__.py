try:
	import pymysql
	pymysql.install_as_MySQLdb()
except Exception:
	# PyMySQL not available in this environment — installs may be required.
	pass

