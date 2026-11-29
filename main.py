import math
from collections import Counter

def xor_obfuscate(data: bytes, key: bytes) -> bytes:
    """
    Applies XOR obfuscation to data using a repeating key.
    """
    obfuscated_bytes = bytearray(len(data))
    for i in range(len(data)):
        obfuscated_bytes[i] = data[i] ^ key[i % len(key)] # XOR operation
    return bytes(obfuscated_bytes)

def calculate_entropy(data: bytes) -> float:
    """
    Calculates the Shannon entropy of a byte string.
    Entropy measures the average uncertainty or 'randomness' of the data.
    A higher entropy value indicates more randomness.
    """
    if not data:
        return 0.0

    # Count frequency of each byte (0-255)
    byte_counts = Counter(data)
    total_bytes = len(data)

    entropy = 0.0
    for count in byte_counts.values():
        # Probability of this byte occurring
        probability = count / total_bytes
        # Shannon entropy formula: -p * log2(p)
        entropy -= probability * math.log2(probability)
    return entropy

if __name__ == "__main__":
    # Original data representing a sensitive string or code snippet
    original_data_str = "This is a secret configuration string for a software application. It should not be easily readable."
    original_data_bytes = original_data_str.encode('utf-8')

    # A simple XOR key (in a real scenario, this would be more complex/dynamic)
    xor_key = b"MySuperSecretKey123!"

    print("--- XOR Obfuscation and Entropy Demonstration ---")
    print(f"\nOriginal Data (UTF-8): {original_data_str}")
    print(f"Original Data (Bytes): {original_data_bytes[:70]}...") # Show truncated bytes
    print(f"Original Data Length: {len(original_data_bytes)} bytes")

    # Calculate entropy of the original data
    original_entropy = calculate_entropy(original_data_bytes)
    print(f"Entropy of Original Data: {original_entropy:.4f} bits/byte")

    # Apply XOR obfuscation
    obfuscated_data_bytes = xor_obfuscate(original_data_bytes, xor_key)
    print(f"\nObfuscated Data (Bytes): {obfuscated_data_bytes[:70]}...") # Show truncated bytes
    print(f"Obfuscated Data Length: {len(obfuscated_data_bytes)} bytes")

    # Calculate entropy of the obfuscated data
    obfuscated_entropy = calculate_entropy(obfuscated_data_bytes)
    # This is the core demonstration: obfuscated data often has higher entropy
    print(f"Entropy of Obfuscated Data: {obfuscated_entropy:.4f} bits/byte")

    # Demonstrate decryption (applying XOR with the same key reverses the process)
    decrypted_data_bytes = xor_obfuscate(obfuscated_data_bytes, xor_key)
    decrypted_data_str = decrypted_data_bytes.decode('utf-8')
    print(f"\nDecrypted Data (UTF-8): {decrypted_data_str}")
    print(f"Decryption successful: {original_data_bytes == decrypted_data_bytes}")

    print("\n--- Conclusion ---")
    print("Notice that the entropy of the obfuscated data is often HIGHER than the original data.")
    print("This makes the obfuscated data appear more 'random' or 'noisy' to entropy analysis tools.")
    print("However, despite the increased entropy, the data is easily reversible with the correct XOR key.")
    print("This demonstrates why entropy alone is an insufficient metric for assessing the security")
    print("or 'hiddenness' of XOR-obfuscated content, as the article explains.")
