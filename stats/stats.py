"""Draws stats/stats.webp: public GitHub numbers on the glass panel. Run by .github/workflows/stats.yml."""
import json
import os
import urllib.request
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
USER = os.environ.get("STATS_USER", "TheBerwin")
QUERY = """query($login: String!) { user(login: $login) {
  followers { totalCount }
  contributionsCollection { contributionCalendar { totalContributions
    weeks { contributionDays { contributionCount date } } } }
  repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
    totalCount
    nodes { stargazerCount languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
      edges { size node { name color } } } } } } }"""
WHITE, SOFT, GREEN = (247, 251, 247), (176, 190, 180), (127, 227, 164)


def fetch():
    body = json.dumps({"query": QUERY, "variables": {"login": USER}}).encode()
    request = urllib.request.Request(
        "https://api.github.com/graphql", body, {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    if data.get("errors"):
        raise SystemExit(data["errors"])
    return data["data"]["user"]


def font(weight, size):
    return ImageFont.truetype(str(HERE / "fonts" / f"Inter-{weight}.otf"), size)


def curve(values, x0, x1, top, bottom):
    """Smooth line through the days that never dips below zero (monotone steps)."""
    peak, step, points = max(values) or 1, (x1 - x0) / (len(values) - 1), []
    for i, (a, b) in enumerate(zip(values, values[1:])):
        for k in range(24):
            t = k / 24
            v = a + (b - a) * t * t * (3 - 2 * t)
            points.append((x0 + (i + t) * step, bottom - (bottom - top) * v / peak))
    return points + [(x1, bottom - (bottom - top) * values[-1] / peak)]


def draw(user):
    image = Image.open(HERE / "panel.webp").convert("RGBA")
    pen = ImageDraw.Draw(image)
    repos, calendar = user["repositories"], user["contributionsCollection"]["contributionCalendar"]
    numbers = [
        ("Contributions in a year", calendar["totalContributions"]),
        ("Public projects", repos["totalCount"]),
        ("Stars", sum(r["stargazerCount"] for r in repos["nodes"])),
        ("Followers", user["followers"]["totalCount"]),
    ]
    if not user["followers"]["totalCount"]:
        days = [d for w in calendar["weeks"] for d in w["contributionDays"]][-31:]
        numbers[3] = ("Active days in a month", sum(d["contributionCount"] > 0 for d in days))
    for i, (label, value) in enumerate(numbers):
        x, y = 72 + (i % 2) * 370, 58 + (i // 2) * 128
        pen.text((x, y), f"{value:,}".replace(",", " "), font=font("Bold", 60), fill=WHITE)
        pen.text((x, y + 72), label, font=font("Medium", 26), fill=SOFT)

    sizes, colors = {}, {}
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            sizes[name] = sizes.get(name, 0) + edge["size"]
            colors[name] = edge["node"]["color"] or "#8b949e"
    total, x0, x1 = sum(sizes.values()) or 1, 870, 1612
    top = sorted(sizes, key=sizes.get, reverse=True)[:6]
    pen.text((x0, 62), "Most used languages", font=font("Bold", 32), fill=WHITE)
    shown, bar = sum(sizes[n] for n in top) or 1, Image.new("RGBA", (x1 - x0, 22))
    x = 0.0
    for name in top:
        width = (x1 - x0) * sizes[name] / shown
        ImageDraw.Draw(bar).rectangle((round(x), 0, round(x + width) - 3, 22), fill=colors[name])
        x += width
    mask = Image.new("L", (bar.width * 4, 88))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, 87), 44, fill=255)
    image.paste(bar, (x0, 124), Image.composite(mask.resize(bar.size), Image.new("L", bar.size), bar.getchannel("A")))
    for i, name in enumerate(top):
        x, y = x0 + (i % 2) * 380, 176 + (i // 2) * 44
        pen.ellipse((x, y + 8, x + 18, y + 26), fill=colors[name])
        pen.text((x + 32, y), name, font=font("Medium", 26), fill=WHITE)
        pen.text((x + 340, y), f"{100 * sizes[name] / total:.1f} %", font=font("Medium", 26), fill=SOFT, anchor="ra")

    days = [d for w in calendar["weeks"] for d in w["contributionDays"]][-31:]
    values = [d["contributionCount"] for d in days]
    x0, top_y, bottom = 72, 398, 516
    pen.text((x0, 338), "Last 31 days", font=font("Medium", 26), fill=SOFT)
    pen.text((x1, 338), f"best day {max(values)}", font=font("Medium", 26), fill=SOFT, anchor="ra")
    line, scale = curve(values, x0, x1, top_y, bottom), 2
    layer = Image.new("RGBA", (image.width * scale, image.height * scale))
    lp = ImageDraw.Draw(layer)
    for a, b in zip(line, line[1:]):
        for px in range(round(a[0] * scale), round(b[0] * scale)):
            y = round(a[1] * scale)
            lp.line((px, y, px, bottom * scale), fill=GREEN + (38,))
    lp.line([(px * scale, py * scale) for px, py in line], fill=GREEN + (255,), width=5 * scale, joint="curve")
    image.alpha_composite(layer.resize(image.size, Image.LANCZOS))
    pen = ImageDraw.Draw(image)
    for i in range(0, len(days), 5):
        px = x0 + (x1 - x0) * i / (len(days) - 1)
        day = date.fromisoformat(days[i]["date"])
        anchor = "la" if i == 0 else "ra" if i == len(days) - 1 else "ma"
        pen.text((px, 534), f"{day:%b} {day.day}", font=font("Medium", 22), fill=SOFT, anchor=anchor)
    image.save(HERE / "stats.webp", quality=90, method=6)


if __name__ == "__main__":
    draw(fetch())
