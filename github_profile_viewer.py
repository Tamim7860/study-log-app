import requests


def get_github_profile(username):
    url = f"https://api.github.com/users/{username}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        print("GitHub Profile")
        print("--------------")
        print("Username:", data["login"])
        print("Name:", data["name"])
        print("Public repos:", data["public_repos"])
        print("Followers:", data["followers"])
        print("Profile link:", data["html_url"])

    elif response.status_code == 404:
        print("User not found.")

    else:
        print("Something went wrong.")
        print("Status code:", response.status_code)


username = input("Enter GitHub username: ")
get_github_profile(username)