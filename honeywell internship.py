import os

def encrypt_decrypt_file(file_path, key, mode):
    try:
        # Reading the data from the file
        with open(file_path, 'rb') as f:
            data = f.read()
        
        # Repeating the key to match the length of the file data
        key_bytes = key.encode('utf-8')
        repeated_key = (key_bytes * (len(data) // len(key_bytes) + 1))[:len(data)]
        
        # XOR Operation (Core Encryption/Decryption logic)
        processed_data = bytes(b1 ^ b2 for b1, b2 in zip(data, repeated_key))
        
        # Determining the output file name based on the mode selected
        output_file = file_path + ".enc" if mode == 'E' else file_path.replace(".enc", "_restored.txt")
        
        # Writing the processed data into the new file
        with open(output_file, 'wb') as f:
            f.write(processed_data)
            
        print(f"\n[Success] File successfully saved as: {output_file}")
    except Exception as e:
        print(f"Error occurred: {e}")

# --- Main Program Loop ---
print("=== File Encryption & Decryption Tool ===")

file_name = input("Enter file path/name (e.g., test.txt): ")
choice = input("Do you want to Encrypt or Decrypt? (E/D): ").upper()
secret_key = input("Enter a strong Password/Key: ")

if choice in ['E', 'D']:
    encrypt_decrypt_file(file_name, secret_key, choice)
else:
    print("Invalid choice! Please select either 'E' or 'D'.")
