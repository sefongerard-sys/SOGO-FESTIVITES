import os
import requests

PAGE_ID = os.environ.get("FB_PAGE_ID")
ACCESS_TOKEN = os.environ.get("FB_ACCESS_TOKEN")

def publier_sur_facebook(message):
    url = f"https://facebook.com{PAGE_ID}/feed"
    payload = {
        "message": message,
        "access_token": ACCESS_TOKEN
    }
    reponse = requests.post(url, data=payload)
    return reponse.json()

if __name__ == "__main__":
    # Lit le texte généré dans un fichier post.txt
    with open("post.txt", "r", encoding="utf-8") as f:
        contenu = f.read()
    print(publier_sur_facebook(contenu))
