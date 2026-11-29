import json, os, re
M = os.path.expanduser("~/media")
RAW = "https://github.com/moneywhatifsvideos/moneywhatifs-media/raw/main/"
posts = json.load(open(f"{M}/runs/2026-11-29/posts.json"))

# captions for backlog videos come from the older packs
def old_caption(slug):
    for pk in ("2026-11-21.md", "2026-11-23.md"):
        t = open(f"{M}/packs/{pk}").read()
        i = t.find(f"**Download video:** [{slug}.mp4]")
        if i < 0: continue
        sec = t[i:]
        title = re.search(r"\*\*Title:\*\*\s*```\n(.*?)\n```", sec, re.S)
        cap = re.search(r"\*\*Caption:\*\*\s*```\n(.*?)\n```", sec, re.S)
        tags = re.search(r"\*\*YouTube tags:\*\* (.*)", sec)
        head = t[:i].rsplit("## ", 1)[1].split("\n")[0]
        return (title.group(1) if title else head.split(": ", 1)[1]), cap.group(1), (tags.group(1) if tags else "")
    raise SystemExit("no caption for " + slug)

L = ["# Posting pack: Mon 30 Nov – Sun 6 Dec 2026 (YouTube + TikTok)", "",
     "**You post everything in this pack yourself, on both YouTube and TikTok.** Nothing is scheduled in Metricool (it's for analytics only).", "",
     "- **YouTube:** in YouTube Studio, upload each video, paste the title and caption, set the thumbnail, then choose *Schedule* and pick the date and time below (UK time). Set **Made for kids: No**. For **Altered or synthetic content**, choose **No** (it's a cartoon).",
     "- **TikTok:** on a computer, go to tiktok.com/tiktokstudio/upload, paste the caption (the title isn't needed on TikTok), turn on **AI-generated content** where the table says ON, then use the Schedule toggle (up to 10 days ahead). Or post from your phone at the time.", "",
     "Four slots use finished backlog videos on **TikTok only** (YouTube already has them): Mon 16:00 (G07), Wed 19:00 (G09), Fri 10:00 (G01) and Sun 16:00 (G08). Nothing goes on YouTube in those slots. Fri 16:00 is the backlog video G10 on both platforms (its ONS figure is still the latest; the next release is 15 Dec).", "",
     "**Sun 6 Dec 10:00 is empty:** I couldn't get a complete, sourced dataset for a seventh data video this week, so there's nothing to post in that slot.", "",
     "Don't like a video? Just skip it.", "", "Tip: tap the copy icon on each grey box to copy the title or caption.", "",
     "| When | Type | Video | Platforms | TikTok AI label |", "|---|---|---|---|---|"]
sections = []
for p in posts:
    if p["slug"] == "TheMoneyWhatIfs_":
        L.append(f"| **{p['when']}** | {p['type']} | (empty) | — | — |"); continue
    slug = p["slug"]; short = slug.replace("TheMoneyWhatIfs_", "")
    ai = "ON" if p["tiktok_aigc"] else "off"
    L.append(f"| **{p['when']}** | {p['type']} | [{short}]({RAW}{slug}.mp4) | {p['platforms']} | {ai} |")
    title, cap, tags = p["title"], p["description"], ", ".join(p["tags"])
    if title.startswith("(backlog)"):
        title, cap, tags = old_caption(slug)
    day, date, mon, time = p["when"].split()
    s = [f"## {day} {date} {mon}, {time}: {title}", "",
         f"- **Download video:** [{slug}.mp4]({RAW}{slug}.mp4)"]
    if p["platforms"] != "TikTok only":
        s.append(f"- **Thumbnail (YouTube):** [{slug}_thumbnail.png]({RAW}{slug}_thumbnail.png)")
    s.append(f"- **Platforms:** {p['platforms']}")
    s.append(f"- **TikTok AI-generated label:** {ai}")
    if p["platforms"] != "TikTok only" and tags:
        s.append(f"- **YouTube tags:** {tags}")
    s.append("")
    if p["platforms"] != "TikTok only":
        s += ["**Title:**", "", "```", title, "```", ""]
    s += ["**Caption:**", "", "```", cap, "```", ""]
    sections.append("\n".join(s))
out = "\n".join(L) + "\n\n" + "\n".join(sections)
open(f"{M}/packs/2026-11-30.md", "w").write(out)
print(len(sections), "sections")
