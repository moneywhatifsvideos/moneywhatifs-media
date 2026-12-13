# Data-sourcing brief (shared by all data agents)

Channel: "The Money What Ifs" (UK money shorts). We make animated data videos (line races / bar races) that may ONLY show real published figures.

Rules:
- Use WebSearch to find the OFFICIAL source (ONS, Bank of England, HM Land Registry, gov.uk/MHCLG/DESNZ/HMRC, NOMIS, Ofgem, SLC). Read values with WebFetch (it reads CSV/HTML; use offset/paging for long files). ONS time series have CSV downloads at URLs like https://www.ons.gov.uk/generator?format=csv&uri=/<path-to-timeseries>/<dataset> (find the series page first). NOMIS has an API that returns CSV. GitHub-hosted copies of official datasets are acceptable if they clearly mirror the official source.
- Never invent, interpolate or estimate values. Only record points that exist in the source. If a year is missing, leave it missing.
- Record every value and its exact source URL in the markdown note file named below (format: title line, one-paragraph description of the series and units, a "Sources:" list of URLs, then a table of the values). Also save machine-readable values as JSON next to it (same name, .json) — e.g. {"series": {"Gas": {"2000-01": 52.3, ...}}, "units": "...", "notes": "..."}.
- If you cannot get a complete, sourced dataset for a topic within a reasonable effort, say so clearly and try the listed backup topic instead.
- Report back (compact, < 600 words): for each topic — success/fail, the series used (ID), the first and last data point, number of points, any gaps, the latest value and date, 3–4 headline facts computed in Python from the numbers (e.g. multiple since start, peak and date, biggest one-year change), and the file paths written.
