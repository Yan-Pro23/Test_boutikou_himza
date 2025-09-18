# 🧪 Test Boutikou Himza

Ce projet contient une suite de tests automatisés pour le site **BoutikouHimza**.  
Les tests utilisent **Python**, **Selenium** et **Unittest** pour valider les principales fonctionnalités du site (connexion, formulaire, navigation, ajout/modification de produits, etc.).

---

## 📌 Objectif

L'objectif de ce projet est de :
- Vérifier l'inscription et la connexion d'un administrateur.
- Tester les formulaires (cas de succès et d'erreurs).
- Valider les liens de navigation de la barre de menu.
- Simuler un workflow complet (ajout de catégorie, ajout/modification de produit, déconnexion/reconnexion).

---

## 🛠️ Prérequis

Avant d'exécuter les tests, vous devez avoir installé :

- [Python 3.x](https://www.python.org/downloads/)
- [Google Chrome](https://www.google.com/chrome/)
- [ChromeDriver](https://chromedriver.chromium.org/downloads) (version compatible avec votre navigateur)
- Les dépendances Python du projet :

```bash
pip install -r requirements.txt

📂 Structure du projet
Test_boutikou_himza/
│
├── test_unittest.py     # Tests d'inscription, connexion, workflow complet
├── test_formulaire.py   # Tests unitaires des formulaires (cas succès/erreur)
├── test_navbar.py       # Tests de navigation via la barre de menu
├── requirements.txt     # Dépendances Python (Selenium)
├── app.py               # Tests d'inscription, connexion, workflow complet (Selenium seulement sans Unittest)
└── README.md            # Documentation du projet

▶️ Exécution des tests
1 Assurez-vous que le projet BoutikouHimza est démarré en local :
    http://localhost/BoutikouHimza/index.php
    
2 Lancez les tests en utilisant la commande suivante (depuis la racine du projet) :
    python app.py #Selinium seulement
    python test_unittest.py
    python test_formulaire.py
    python test_navbar.py

👥 Membres du groupe
    # Yannick Noe Etienne Barella
    # Cheich Sow Diop
    # Mouhamed Fall
    # Ibrahima Seye

🔗 Liens utiles

Projet principal : https://github.com/Ibrahimaseyehimza/BoutikouHimza.git

Projet de tests : https://github.com/Yan-Pro23/Test_boutikou_himza.git

✅ Résultat attendu

- Les tests doivent ouvrir Google Chrome automatiquement.
- Vérifier visuellement que les étapes (inscription, connexion, ajout de produit, etc.) se      déroulent correctement.
- Un message de succès/échec s'affiche dans le terminal après l'exécution.