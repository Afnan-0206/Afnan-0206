![Afnan B.R. in Bengaluru, India. A green and yellow auto passes the skyline at sunset.](assets/bengaluru.png)

[Portfolio](https://afnan-portfolio-eta.vercel.app/) · [Résumé](https://afnan-portfolio-eta.vercel.app/afnan-br-resume.pdf) · [LinkedIn](https://www.linkedin.com/in/afnan-391912363) · [Email](mailto:brafnan26@gmail.com)

Hey, I’m Afnan. I write Go, C++ and Python. Lately I’ve been chasing race conditions in workflow engines.

### Try these in your browser

**[Clarify by Example](https://github.com/Afnan-0206/clarify-by-examples)** / A table has 32 matches and the page shows 10. How many rows should the CSV contain? [Pick a rule and test both exports](https://afnan-0206.github.io/clarify-by-examples/).

**[BolKhata](https://github.com/Afnan-0206/BolKhata)** / A voice ledger for kirana shops. Say who owes what in Hindi, Hinglish, Kannada, Tamil or English, then check the entry before saving. [Try the demo](https://bolkhata.pages.dev/).

### From the bug diary

[**Two runs, one ID.**](https://github.com/dagucloud/dagu/pull/5377) Dagu keeps temporary runs and regular runs in separate directories. Each checked the other directory before taking an ID. Both could check while the directories were still empty.

I gave two goroutines the same ID and a shared starting signal. Three races, three double bookings. [The test and proposed fix](https://github.com/dagucloud/dagu/pull/5377/files) fit in one PR.

<details>
<summary>Two smaller fixes that shipped</summary>

- [Entire Graph](https://github.com/entireio/entire-graph/pull/446) · A session crosses midnight. Which calls belong in today’s usage report?
- [OpenJarvis](https://github.com/open-jarvis/OpenJarvis/pull/1321) · Made room for the approval bell so other controls don’t cover it.

</details>

### On my workbench

**[IsoCheck](https://github.com/Afnan-0206/IsoCheck)** · Give it a log of database reads and writes. It looks for cycles that reveal isolation problems. [Try the playground ↗](https://isocheck.pages.dev/#/playground)

**[InferLoad](https://github.com/Afnan-0206/inferLoad)** · An LLM can feel slow for two very different reasons. You wait ages for the first word, or the answer keeps stalling halfway through. InferLoad measures both as more people hit the server.

**[FieldNote](https://github.com/Afnan-0206/FieldNote)** · A small detour outdoors. A nature journal that keeps observations on your device and turns rough notes into field entries. [Take a look ↗](https://fieldnote-byg.pages.dev/)

<details>
<summary>Also in the drawer</summary>

- [BizPilot](https://github.com/Afnan-0206/BizPilot) turns a customer message into an itemised invoice. [Demo](https://biz-pilot.vercel.app/)
- [Setu](https://github.com/Afnan-0206/setu-reconcile) matches payment records to invoices and explains ambiguous matches.
- [Recoup](https://github.com/Afnan-0206/recoup) diagnoses failed payments and suggests when to retry.
- [Cortex](https://github.com/Afnan-0206/Cortex) pairs players for live memory and logic challenges.
- [NammaFix AI](https://github.com/Afnan-0206/nammafix-ai) maps civic reports onto a 3D view of city wards.

</details>

### Open source

<!-- activity:start -->
![12 merged PRs across 5 external repositories, 16 open PRs, 29 stars on original repositories](assets/activity.svg)

**Last three merges**

- [entireio/entire-graph #441](https://github.com/entireio/entire-graph/pull/441) · 2026-12-21
- [entireio/entire-graph #444](https://github.com/entireio/entire-graph/pull/444) · 2026-12-20
- [entireio/entire-graph #443](https://github.com/entireio/entire-graph/pull/443) · 2026-12-20
<!-- activity:end -->

[All merged work](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Amerged+-user%3AAfnan-0206&type=pullrequests) · [Open PRs](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Aopen+-user%3AAfnan-0206&type=pullrequests) · [Daily refresh](scripts/refresh.py)
