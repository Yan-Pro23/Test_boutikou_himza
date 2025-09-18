import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class FormulairesTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("http://localhost/BoutikouHimza/index.php?=")
        self.wait = WebDriverWait(self.driver, 15)

    def tearDown(self):
        time.sleep(2)  # voir le résultat
        self.driver.quit()

    def fill_input(self, name, value):
        input_field = self.wait.until(EC.presence_of_element_located((By.NAME, name)))
        input_field.clear()
        input_field.send_keys(value)

    def click_button(self, name):
        button = self.wait.until(EC.element_to_be_clickable((By.NAME, name)))
        button.click()

    def test_login_success(self):
        """Connexion réussie avec email et mot de passe corrects"""
        self.click_button("se_connecter")
        self.fill_input("email", "admin@gmail.com")
        self.fill_input("mot_de_passe", "00000000")
        self.click_button("login")

        # Vérification que l'on est bien connecté
        time.sleep(1)
        self.assertIn("dashboard", self.driver.current_url.lower() or "index")

    def test_login_failure(self):
        """Connexion échouée avec mot de passe incorrect"""
        self.click_button("se_connecter")
        self.fill_input("email", "admin@gmail.com")
        self.fill_input("mot_de_passe", "mauvais_mdp")
        self.click_button("login")

        # Vérifier que le message d'erreur apparaît
        error_message = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".alert-danger"))
        )
        self.assertTrue("email ou mot de passe incorrect" in error_message.text.lower())

    def test_login_empty_email(self):
        """Tentative de connexion avec email vide"""
        self.click_button("se_connecter")
        self.fill_input("email", "")
        self.fill_input("mot_de_passe", "00000000")
        self.click_button("login")

        # Vérification du message d'erreur
        error_message = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".alert-danger"))
        )
        self.assertTrue("email requis" in error_message.text.lower())

    def test_login_short_password(self):
        """Tentative de connexion avec mot de passe trop court"""
        self.click_button("se_connecter")
        self.fill_input("email", "admin@gmail.com")
        self.fill_input("mot_de_passe", "123")
        self.click_button("login")

        # Vérification du message d'erreur
        error_message = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".alert-danger"))
        )
        self.assertTrue("mot de passe trop court" in error_message.text.lower())


if __name__ == "__main__":
    unittest.main()
