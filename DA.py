import requests
from bs4 import BeautifulSoup

def getGridData(url):
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    lines = [line.strip() for line in soup.get_text("\n").split("\n") if line.strip()]
    points = []

    i = 0
    while i < len(lines) - 2:
        try:
            x = int(lines[i])
            char = lines[i + 1]
            y = int(lines[i + 2])
            points.append((x, y, char))
            i += 3
        except ValueError:
            i += 1

    if not points:
        print("No data found")
        return
    
    maxX = max(x for x, _, _ in points)
    maxY = max(y for _, y, _ in points)

    grid = [[" " for _ in range(maxX + 1)] for _ in range(maxY + 1)]

    for x, y, char in points:
        grid[y][x] = char

    for row in reversed(grid):
        print("".join(row))


def main():
    url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
    getGridData(url)


if __name__ == "__main__":
    main()