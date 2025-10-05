from bs4 import BeautifulSoup
import requests


def requests_on_toto(url):
    html = requests.get(url).text
    soup = BeautifulSoup(html, 'lxml')
    games = soup.find_all('section', class_='_listItem_20m8r_6')

    for game in games:
        players = game.find_all('h3', class_='_label-lg-500_6u7q7_92 _nowrap_6u7q7_152 _teamName_rsisb_114')
        playerlist = [tag.get_text(strip=True) for tag in players]
        raw_odds = game.find_all('span', class_='_label-lg-700_6u7q7_104')
        odds = [tag.get_text(strip=True) for tag in raw_odds]

        if len(odds) > 2:
            continue

        print(playerlist)
        print(odds)
        print('--------')
        print("\n")

requests_on_toto('https://sport.toto.nl/wedden/12/tennis/wedstrijden')