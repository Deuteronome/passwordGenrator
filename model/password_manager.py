import json

class PasswordManager:
    def __init__(self, source):
        self.source = source

        with open(self.source) as f:
            self.passwords = json.load(f)


    def save_passwords(self):
        with open(self.source, "w") as f:
            json.dump(self.passwords, f)

    def check_account(self, account):
        if account in self.passwords:
            return True
        else:
            return False

    def get_password(self, account):
        return self.passwords[account]

    def set_password(self, account, password):
        self.passwords[account] = password

    def change_password(self, account, password):
        self.passwords[account] = password
        self.save_passwords()

    def del_account(self,account):
        del self.passwords[account]
        self.save_passwords()

    def create_account(self, name, password):
        self.passwords[name] = password
        self.save_passwords()