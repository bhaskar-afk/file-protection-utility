from cryptography.fernet import Fernet
import os

class FileProtector:
    def __init__(self, key_filename="secret.key"):
        self.key_filename = key_filename
        self.key = None

    def generate_key(self):
        """Generates a new encryption key and saves it to a file."""
        self.key = Fernet.generate_key()
        with open(self.key_filename, "wb") as key_file:
            key_file.write(self.key)
        print(f"[+] New key generated and saved to {self.key_filename}")

    def load_key(self):
        """Loads the encryption key from the current directory."""
        if not os.path.exists(self.key_filename):
            print("[-] Key file not found. Please generate a key first.")
            return False
        
        with open(self.key_filename, "rb") as key_file:
            self.key = key_file.read()
        return True

    def encrypt_file(self, target_file):
        """Encrypts a file's contents."""
        if not self.key:
            print("[-] No key loaded. Cannot encrypt.")
            return
        fernet = Fernet(self.key)
        with open(target_file, "rb") as file:
            original_data = file.read()
        encrypted_data = fernet.encrypt(original_data)
        with open(target_file, "wb") as file:
            file.write(encrypted_data)
            
        print(f"[+] '{target_file}' has been successfully encrypted.")

    def decrypt_file(self, target_file):
        """Decrypts a file's contents."""
        if not self.key:
            print("[-] No key loaded. Cannot decrypt.")
            return

        fernet = Fernet(self.key)
        with open(target_file, "rb") as file:
            encrypted_data = file.read()
        try:
            decrypted_data = fernet.decrypt(encrypted_data)
        except Exception as e:
            print("[-] Decryption failed. Invalid key or corrupted file.")
            return
        with open(target_file, "wb") as file:
            file.write(decrypted_data)
            
        print(f"[+] '{target_file}' has been successfully decrypted.")
if __name__ == "__main__":
    protector = FileProtector()
    test_filename = "my_secret_data.txt"
    with open(test_filename, "w") as f:
        f.write("This is highly confidential information that needs protecting.")
    
    print(f"Created '{test_filename}' for testing.\n")
    protector.generate_key()
    protector.load_key()
    protector.encrypt_file(test_filename)
    protector.decrypt_file(test_filename)