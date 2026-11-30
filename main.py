import sys

from sqlalchemy import label
from connexion import connecter
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QVBoxLayout, QWidget,QMessageBox,QLineEdit,QTableWidget, QTableWidgetItem




def rechercher_produits():
    global table

    connexion = connecter()

    curseur = connexion.cursor()

    requete = """
    SELECT libelleProduit, stockEntrepot,
            stockMinEntrepot, idFournisseur
    FROM Produit
    WHERE stockEntrepot < stockMinEntrepot
        ORDER BY idFournisseur
    """ 
    curseur.execute(requete)

    resultats = curseur.fetchall()

    if len(resultats) == 0:
        label_nombre.setText("Aucun produit en rupture de stock.")
    else:
        label_nombre.setText(
            f"Nombre de produits en rupture : {len(resultats)}"
            )

    table.setRowCount(0)
    
    table.setRowCount(len(resultats))
    for ligne, donnees in enumerate(resultats):
        for colonne, valeur in enumerate(donnees):
            cellule = QTableWidgetItem(str(valeur))
            table.setItem(ligne, colonne, cellule)

    curseur.close()
    connexion.close()

app = QApplication(sys.argv)

fenetre = QWidget()
layout = QVBoxLayout()




titre = QLabel("Bienvenue sur Easy Bee !")
layout.addWidget(titre)

table = QTableWidget()
table.setColumnCount(4)

table.setHorizontalHeaderLabels(["Produit",
                                 "Stock Entrepôt",
                                 "Stock Minimum",
                                 "Fournisseur"])
table.resizeColumnsToContents()
layout.addWidget(table)

label_nombre = QLabel("Nombre de produits en rupture : 0")
layout.addWidget(label_nombre)

bouton = QPushButton("Rechercher")
bouton.clicked.connect(rechercher_produits)

champ_recherche = QLineEdit()   
champ_recherche.setPlaceholderText("Rechercher un produit...")
fenetre.setWindowTitle("Easy Bee")
fenetre.resize(800, 600)


layout.addWidget(champ_recherche)

layout.addWidget(bouton)
bouton_panier = QPushButton("Voir mon panier")
layout.addWidget(bouton_panier)
fenetre.setLayout(layout)
fenetre.show()



app.exec()



