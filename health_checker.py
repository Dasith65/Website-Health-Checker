import requests

sites = ["https://api.github.com", "https://www.google.com", "https://mehema-ekka.com"]

for site in sites:
    try:
        r = requests.get(site)
        if r.status_code == 200:
            print(site, "Up")
        else:
            print(site, "Down")
    except:
        print(site, "Can't connect this")
