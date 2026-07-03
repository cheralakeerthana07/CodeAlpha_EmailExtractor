import re

print("=" * 50)
print(" Email Extractor ")
print("=" * 50)

try:
    with open("emails.txt", "r") as file:
        text = file.read()

    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",text)

    if emails:
        print("\nEmail addresses found:\n")

        for email in emails:
            print(email)
    
    else:
        print("No email addresses found.")

except FileNotFoundError:
    print("Error: emails.txt file not found.")
