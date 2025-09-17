import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def main():
    #  Ouvrir Chrome et aller sur Boutikou Himza
    driver = webdriver.Chrome()
    driver.get("http://localhost/BoutikouHimza/index.php?=")

    #  Vérifier que la page contient bien "Boutikou" dans le titre
    assert "Boutikou" in driver.title


    """
        S'inscrire en tant qu'admin 
    """

    # #  Cliquer sur le bouton "inscription"
    # submit_button = WebDriverWait(driver, 10).until(
    #     EC.element_to_be_clickable((By.NAME, "inscription"))
    # )
    # submit_button.click()

    # #  Remplir le champ prenom
    # prenom_input = WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.NAME, "prenom"))
    # )
    # prenom_input.clear()
    # prenom_input.send_keys("admin")

    # #  Remplir le champ email
    # email_input = WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.NAME, "email"))
    # )
    # email_input.clear()
    # email_input.send_keys("admin@gmail.com")

    # #  Remplir le champ mot de passe
    # password_input = WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.NAME, "mot_de_passe"))
    # )
    # password_input.clear()
    # password_input.send_keys("00000000")

    # #  Remplir le champ mot de passe confirmation
    # password_input = WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.NAME, "mot_de_passeConfirm"))
    # )
    # password_input.clear()
    # password_input.send_keys("00000000")

    # #  Cliquer sur le bouton "M'inscrire"
    # submit_button = WebDriverWait(driver, 10).until(
    #     EC.element_to_be_clickable((By.NAME, "s_inscrire"))
    # )
    # submit_button.click()


    """
        Se connecter en tant qu'admin 
    """

    #  Cliquer sur le bouton "se_connecter"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "se_connecter"))
    )
    submit_button.click()

    #  Remplir le champ email
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "email"))
    )
    email_input.clear()
    email_input.send_keys("admin@gmail.com")

    #  Remplir le champ mot de passe
    password_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "mot_de_passe"))
    )
    password_input.clear()
    password_input.send_keys("00000000")

    #  Cliquer sur le bouton "Se connecter"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "login"))
    )
    submit_button.click()

    #  Cliquer sur le bouton "Catégories"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "categorie"))
    )
    submit_button.click()

    """
        Ajout une catégorie différente : Matériel Informatique 
    """

    #  Cliquer sur le champs "Ajouter une catégorie"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "add_categorie"))
    )
    submit_button.click()

     #  Remplir le champ nom de la catégorie
    categorie_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "nom"))
    )
    categorie_input.clear()
    categorie_input.send_keys("Matériel Informatique")

    
    #  Cliquer sur le bouton "Ajouter une catégorie"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "ajouter"))
    )
    submit_button.click()



    """
        Ajout d'une autre catégorie différente : Livre 
    """

    
    #  Cliquer sur le champs "Ajouter une catégorie"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "add_categorie"))
    )
    submit_button.click()

     #  Remplir le champ nom de la catégorie
    categorie_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "nom"))
    )
    categorie_input.clear()
    categorie_input.send_keys("Livre")

    
    #  Cliquer sur le bouton "Ajouter une catégorie"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "ajouter"))
    )
    submit_button.click()


    """
        Ajout d'une autre catégorie différente : Accessoires Téléphone 
    """    
    #  Cliquer sur le champs "Ajouter une catégorie"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "add_categorie"))
    )
    submit_button.click()

     #  Remplir le champ nom de la catégorie
    categorie_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "nom"))
    )
    categorie_input.clear()
    categorie_input.send_keys("Accessoires Téléphone")

    
    #  Cliquer sur le bouton "Ajouter une catégorie"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "ajouter"))
    )
    submit_button.click()

    """
        Ajout d'une autre catégorie différente : Produits Ménagers 
    """    
    #  Cliquer sur le champs "Ajouter une catégorie"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "add_categorie"))
    )
    submit_button.click()

     #  Remplir le champ nom de la catégorie
    categorie_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "nom"))
    )
    categorie_input.clear()
    categorie_input.send_keys("Produits Ménagers")

    
    #  Cliquer sur le bouton "Ajouter une catégorie"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "ajouter"))
    )
    submit_button.click()

    
    # """
    #     Modification d'une catégorie : Accessoires  
    # """    
    # #  Cliquer sur le champs "Ajouter une catégorie"
    # submit_button = WebDriverWait(driver, 10).until(
    #     EC.element_to_be_clickable((By.NAME, "modifier"))
    # )
    # submit_button.click()

    #  #  Remplir le champ nom de la catégorie
    # categorie_input = WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.NAME, "nom"))
    # )
    # categorie_input.clear()
    # categorie_input.send_keys("Accessoires")

    
    # #  Cliquer sur le bouton "modifier la catégorie"
    # submit_button = WebDriverWait(driver, 10).until(
    #     EC.element_to_be_clickable((By.NAME, "modifier_categorie"))
    # )
    # submit_button.click()

    
    """
        Retour au dashboard puis aller à la page produits 
    """ 

    #  Cliquer sur le bouton "Retour au dashboard"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "return"))
    )
    submit_button.click()

    
    #  Cliquer sur le bouton "Produits"
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "produits"))
    )
    submit_button.click()

















     #  Vérifier que la page ne contient pas "No results found."
    assert "No results found." not in driver.page_source

    #  Attendre quelques secondes pour voir le résultat puis fermer
    WebDriverWait(driver, 5).until(lambda d: True)  # Pause courte
    #driver.close()
    time.sleep(10)



if __name__ == "__main__":
    main()