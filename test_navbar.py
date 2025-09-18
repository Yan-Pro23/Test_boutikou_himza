import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class NavigationTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("http://localhost/BoutikouHimza/index.php?=")
        self.wait = WebDriverWait(self.driver, 15)

    def tearDown(self):
        time.sleep(3)  # voir le résultat avant fermeture
        self.driver.quit()

    def click_nav_link(self, link_text):
        driver = self.driver

        # Ouvrir le menu collapse si nécessaire
        toggler = driver.find_element(By.CLASS_NAME, "navbar-toggler")
        if toggler.is_displayed():
            toggler.click()
            time.sleep(1)  # petite pause pour que le menu s'ouvre

        # Cliquer sur le lien
        button = self.wait.until(EC.visibility_of_element_located((By.LINK_TEXT, link_text)))
        driver.execute_script("arguments[0].scrollIntoView(true);", button)
        button.click()
        time.sleep(2)  # laisser la page se charger

    def test_navigation_links(self):
        driver = self.driver

        # Test lien Livre
        self.click_nav_link("Livre")
        self.assertIn("categorie=Livres", driver.current_url)

        # Test lien Accessoire
        self.click_nav_link("Accessoire")
        self.assertIn("categorie=Accessoire", driver.current_url)

        # Test lien Matériel informatique
        self.click_nav_link("Matériel informatique")
        self.assertIn("categorie=Materiel", driver.current_url)


if __name__ == "__main__":
    unittest.main()
