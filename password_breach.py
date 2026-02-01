
import requests
import hashlib
def check_pwd_leaks(password):
    # 1 Hash the password
    sha1password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    # 2 Split the hash: first 5 chars (prefix) and the rest (tail)
    first5_char, tail = sha1password[:5], sha1password[5:]
    # 3 Request data from API
    url = "https://api.pwnedpasswords.com/range/" + first5_char
    resp = requests.get(url)
    hashes = (resp.text).splitlines()
    found = False

    for line in hashes:
        response_tail, count = line.split(":")
        if tail == response_tail:
            print(f"Password is found! It has been leaked {count} times.")
            found = True
            break
    if not found:
        print("Password secure")


user_pass = input("Enter a password to check: ")
check_pwd_leaks(user_pass)