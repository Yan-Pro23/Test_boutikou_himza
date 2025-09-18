import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class BoutikouHimzaTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("http://localhost/BoutikouHimza/index.php")
        self.wait = WebDriverWait(self.driver, 15)
        self.assertIn("Boutikou", self.driver.title)

    def tearDown(self):
        time.sleep(5)
        self.driver.quit()

    def click_button(self, name):
        button = self.wait.until(EC.visibility_of_element_located((By.NAME, name)))
        button.click()

    def fill_input(self, name, value):
        input_field = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
        input_field.clear()
        input_field.send_keys(value)

    def select_option(self, select_name, option_text):
        select_elem = self.wait.until(EC.presence_of_element_located((By.NAME, select_name)))
        select = Select(select_elem)
        self.wait.until(lambda d: option_text in [o.text for o in select.options])
        select.select_by_visible_text(option_text)

    def test_01_inscription_admin(self):
        # Cliquer sur le bouton "inscription"
        submit_button = self.wait.until(EC.element_to_be_clickable((By.NAME, "inscription")))
        submit_button.click()

        self.fill_input("prenom", "admin")
        self.fill_input("email", "admin@gmail.com")
        self.fill_input("mot_de_passe", "00000000")
        self.fill_input("mot_de_passeConfirm", "00000000")

        submit_button = self.wait.until(EC.element_to_be_clickable((By.NAME, "s_inscrire")))
        submit_button.click()

    def test_02_full_workflow(self):
        # Connexion
        self.click_button("se_connecter")
        self.fill_input("email", "admin@gmail.com")
        self.fill_input("mot_de_passe", "00000000")
        self.click_button("login")

        # Ajouter Catégorie
        self.click_button("categorie")
        self.click_button("add_categorie")
        self.fill_input("nom", "Livres")
        self.click_button("ajouter")
        self.wait.until(EC.element_to_be_clickable((By.NAME, "return")))
        self.click_button("return")

        # Ajouter Produit
        self.click_button("produits")
        self.click_button("add_produit")
        self.fill_input("nom", "telephone")
        self.fill_input("prix", "120")
        self.fill_input("description", "telephone Iphone X de nouvelle génération")
        self.fill_input("image", r"C:\Users\DELL\Pictures\img\accesoir12jpg.jpg")
        self.select_option("id_categorie", "Livres")
        self.click_button("ajouter_produit")

        # Modifier Produit
        self.click_button("modifier")
        self.fill_input("nom", "Ordinateur Portable")
        self.click_button("modifier_produit")
        self.wait.until(EC.element_to_be_clickable((By.NAME, "return")))
        self.click_button("return")

        # Déconnexion et reconnexion
        self.click_button("deconnexion")
        self.click_button("se_connecter")
        self.fill_input("email", "admin@gmail.com")
        self.fill_input("mot_de_passe", "00000000")
        self.click_button("login")
        self.click_button("view_home")

if __name__ == "__main__":
    unittest.main()
