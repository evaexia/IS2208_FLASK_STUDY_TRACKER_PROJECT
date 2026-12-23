import os
# key = os.urandom(16).hex()

# print(f"Your super duper secret key: \n     {key} \nDON'T SHARE THIS KEY WITH ANYONE")

def generate_secret_key():
    return str(os.urandom(16).hex())