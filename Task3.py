
import random
import string

# Prompt user for desired password length
length = int(input("Enter the desired password length: "))

# Define character sets
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation

# Combine all character sets
all_chars = lowercase + uppercase + digits + symbols

# Generate password
password = ''.join(random.choice(all_chars) for _ in range(length))

# Display the password
print(f"\nGenerated Password: {password}")



