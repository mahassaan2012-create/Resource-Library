import string
import secrets

def generate_random_code():
    # 1. Define character pools
    letters = string.ascii_letters       # a-z, A-Z
    digits = string.digits               # 0-9
    symbols = string.punctuation         # !, @, #, etc.
    
    # 2. Combine all pools into one pool
    all_characters = letters + digits + symbols
    
    # 3. Securely pick a random length between 8 and 12
    code_length = secrets.choice(range(8, 13))
    
    # 4. Generate the random secure string
    secure_code = ''.join(secrets.choice(all_characters) for _ in range(code_length))
    
    return secure_code

# Example usage:
generated_code = generate_random_code()
print(f"Generated Code ({len(generated_code)} characters): {generated_code}")