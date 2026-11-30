import mysql.connector

def connecter():
    connexion = mysql.connector.connect(
        host="172.27.0.50",
        port=3306,
        user="grp02Admin",
        password="MonMotDePasse!",
        database="bdEasybee02"
    )

    return connexion

