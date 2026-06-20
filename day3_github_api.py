import httpx

username = input("Enter GitHub username: ")
response = httpx.get(f"https://api.github.com/users/{username}")

data = response.json()

print(response.status_code)
print(type(data))

if response.status_code == 200:
    print(f"Username: {data['login']}")
    print(f"Followers: {data['followers']}")
    print(f"Public Repos: {data['public_repos']}")
else:
    print("User not found.")