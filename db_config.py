import mysql.connector

#Database connection Datile
def get_database_connection():
    connection = mysql.connector.connect(
        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "2sBqmn6fhZF9CA6.root",
        password = "6DOvNHCuEjgXZBBy",
        database = "student_task_manager",
        port = "4000"
    )


    return connection