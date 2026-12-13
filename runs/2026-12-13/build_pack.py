import json, os
M = os.path.expanduser("~/media")
RAW = "https://github.com/moneywhatifsvideos/moneywhatifs-media/raw/main/"
posts = json.load(open(f"{M}/runs/2026-12-13/posts.json"))
L = ["# Posting pack: Mon 14 Dec – Sun 20 Dec 2026 (YouTube + TikTok)", "",
     "**You post everything in this pack yourself, on both YouTube and TikTok.** Nothing is scheduled in Metricool (it's for analytics only).", "",
     "- **YouTube:** in YouTube Studio, upload each video, paste the title and caption, set the thumbnail, then choose *Schedule* and pick the date and time below (UK time). Set **Made for kids: No**. For **Altered or synthetic content**, choose **No** (it's a cartoon).",
     "- **TikTok:** on a computer, go to tiktok.com/tiktokstudio/upload, paste the caption (the title isn't needed on TikTok), turn on **AI-generated content** where the table says ON, then use the Schedule toggle (up to 10 days ahead). Or post from your phone at the time.", "",
     "**Thu 17 Dec 16:00 is empty:** the planned data video (UK household saving ratio) failed the fact-check — the figures I could read didn't match ONS's own bulletins — so I dropped it rather than post doubtful numbers.", "",
     "**Timing notes:**",
     "- **Thu 17 Dec 10:00 (Bank of England)** only makes sense *before* the decision that day. Don't post it late; skip it if you miss the slot.",
     "- **Tue 15 Dec 10:00 (pay vs prices)** says new pay figures are \"out today\" (ONS, 07:00 that morning); the chart runs to September.",
     "- **Wed 16 Dec 19:00 (food prices)** and **Fri 18 Dec 10:00 (youth unemployment)** use the October / July–September figures. ONS publishes newer ones on 16 and 15 Dec; the captions say so.", "",
     "Don't like a video? Just skip it.", "", "Tip: tap the copy icon on each grey box to copy the title or caption.", "",
     "| When | Type | Video | Platforms | TikTok AI label |", "|---|---|---|---|---|"]
sections = []
for p in posts:
    if not p["slug"]:
        L.append(f"| **{p['when']}** | {p['type']} | (empty) | — | — |"); continue
    slug = p["slug"]; short = slug.replace("TheMoneyWhatIfs_", "")
    ai = "ON" if p["tiktok_aigc"] else "off"
    L.append(f"| **{p['when']}** | {p['type']} | [{short}]({RAW}{slug}.mp4) | {p['platforms']} | {ai} |")
    day, date, mon, time = p["when"].split()
    s = [f"## {day} {date} {mon}, {time}: {p['title']}", "",
         f"- **Download video:** [{slug}.mp4]({RAW}{slug}.mp4)",
         f"- **Thumbnail (YouTube):** [{slug}_thumbnail.png]({RAW}{slug}_thumbnail.png)",
         f"- **Platforms:** {p['platforms']}", f"- **TikTok AI-generated label:** {ai}",
         f"- **YouTube tags:** {', '.join(p['tags'])}", "",
         "**Title:**", "", "```", p["title"], "```", "", "**Caption:**", "", "```", p["description"], "```", ""]
    sections.append("\n".join(s))
open(f"{M}/packs/2026-12-14.md", "w").write("\n".join(L) + "\n\n" + "\n".join(sections))
print(len(sections), "sections")
