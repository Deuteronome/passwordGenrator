from model.create_password import create_password as crp
from model.password_manager import PasswordManager

passwords = PasswordManager("./src/passwords.json")

account = input("Pour quel compte voulez vous un mot de passe?")

if passwords.check_account(account):
    print(f"Mot de passe existant pour le compte {account} : {passwords.get_password(account)}")
else :
    new_password = crp()
    passwords.set_password(account, new_password)
    passwords.save_passwords()
    print(f"Nouveau compte {account} créé - mot de passe généré : {passwords.get_password(account)}")