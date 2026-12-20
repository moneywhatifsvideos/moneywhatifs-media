import json, os
M = os.path.expanduser("~/media")
RAW = "https://github.com/moneywhatifsvideos/moneywhatifs-media/raw/main/"
posts = json.load(open(f"{M}/runs/2026-12-20/posts.json"))
L = ["# Posting pack: Mon 21 Dec – Sun 27 Dec 2026 (YouTube + TikTok)", "",
     "**You post everything in this pack yourself, on both YouTube and TikTok.** Nothing is scheduled in Metricool (it's for analytics only).", "",
     "- **YouTube:** in YouTube Studio, upload each video, paste the title and caption, set the thumbnail, then choose *Schedule* and pick the date and time below (UK time). Set **Made for kids: No**. For **Altered or synthetic content**, choose **No** (it's a cartoon).",
     "- **TikTok:** on a computer, go to tiktok.com/tiktokstudio/upload, paste the caption (the title isn't needed on TikTok), turn on **AI-generated content** where the table says ON, then use the Schedule toggle (up to 10 days ahead). Or post from your phone at the time.", "",
     "**Paste the whole caption on TikTok.** Last week's TikToks went up with short labels (\"Tax Trap #finance #fyp #money\") and got 0 comments; each caption here ends with a question people can answer.", "",
     "**Timing notes:**",
     "- **Christmas week:** Thu 24 and Fri 25 Dec slots are Christmas-themed or light (Christmas prices, unwanted presents, the 1p-a-day challenge, the shopping basket). Schedule them ahead so you don't have to post on the day.",
     "- **Wed 23 Dec 10:00 (Boxing Day sale trap)** is meant to go out *before* Boxing Day. The Barclays £253 figure is from Boxing Day 2025 (no 2026 forecast was published); the video says \"last Boxing Day\".",
     "- **Mon 21 Dec 19:00 (TV licence) and Tue 22 Dec 16:00 (60p-a-mile rail cap)** are government plans announced 16–17 Dec; the videos say details aren't final.",
     "- **Sun 27 Dec 19:00 (£100 energy payment)** should go out before payments start on 4 January.", "",
     "Don't like a video? Just skip it.", "", "Tip: tap the copy icon on each grey box to copy the title or caption.", "",
     "| When | Type | Video | Platforms | TikTok AI label |", "|---|---|---|---|---|"]
sections = []
for p in posts:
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
open(f"{M}/packs/2026-12-21.md", "w").write("\n".join(L) + "\n\n" + "\n".join(sections))
print(len(sections), "sections")
