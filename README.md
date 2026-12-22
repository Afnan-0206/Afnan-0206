![Afnan B.R. in Bengaluru, India. A green and yellow auto passes the skyline at sunset.](assets/bengaluru.png)

[Portfolio](https://afnan-portfolio-eta.vercel.app/) · [Résumé](https://afnan-portfolio-eta.vercel.app/afnan-br-resume.pdf) · [LinkedIn](https://www.linkedin.com/in/afnan-391912363) · [Email](mailto:brafnan26@gmail.com)

Hey, I’m Afnan. I write Go, C++ and Python. Lately I’ve been chasing race conditions in workflow engines.

<!-- merge-summary:start -->
[**95 merged PRs**](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Amerged&type=pullrequests) across **12 public repositories** · **26 linked issues closed**
<!-- merge-summary:end -->

### Try these in your browser

**[Clarify by Example](https://github.com/Afnan-0206/clarify-by-examples)** / A table has 32 matches and the page shows 10. How many rows should the CSV contain? [Pick a rule and test both exports](https://afnan-0206.github.io/clarify-by-examples/).

**[BolKhata](https://github.com/Afnan-0206/BolKhata)** / A voice ledger for kirana shops. Say who owes what in Hindi, Hinglish, Kannada, Tamil or English, then check the entry before saving. [Try the demo](https://bolkhata.pages.dev/).

### From the bug diary

**Two loops, one overwritten report.** In [Dagu](https://github.com/dagucloud/dagu/pull/5373), every iteration of a browser step wrote to the same `write-gate.json`. Even using the inner loop’s index would leave two different items called `inner[0]`. I used the full path, so `outer[0]/inner[0]` and `outer[1]/inner[0]` keep separate reports.

That was one of <!-- dagu:start -->15<!-- dagu:end --> [merged Dagu PRs](https://github.com/dagucloud/dagu/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206). I also [cut the wait for downloads on idle pages](https://github.com/dagucloud/dagu/pull/5369) and [added a full-screen YAML editor](https://github.com/dagucloud/dagu/pull/5367) that keeps unsaved changes and undo history.

<details>
<summary>Another Dagu bug I reproduced</summary>

Dagu keeps temporary runs and regular runs in separate directories. Each could check the other directory while both were still empty. I gave two goroutines the same ID and a shared starting signal. Three races, three double bookings. [My test and proposed fix](https://github.com/dagucloud/dagu/pull/5377/files) put the check and creation under one lock.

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

- [Entire Graph](https://github.com/entireio/entire-graph/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) / <!-- entire:start -->6<!-- entire:end --> merged PRs across Go and Python. [Fixed usage reports](https://github.com/entireio/entire-graph/pull/446) so a session crossing midnight only contributes calls inside the requested time range.
- [OpenJarvis](https://github.com/open-jarvis/OpenJarvis/pull/1321) / Fixed a layout collision that hid the approval bell.
- In my own project, Clarify by Example, I added [accessible JSON errors](https://github.com/Afnan-0206/clarify-by-examples/pull/14) and a [command to validate an entire folder](https://github.com/Afnan-0206/clarify-by-examples/pull/16).

<!-- activity:start -->
#### Contributions to other repositories

![27 merged PRs across 6 external repositories, 1 open PRs, 30 stars on original repositories](assets/activity.svg)

<details>
<summary>Public merges by repository</summary>

| External repositories | Merged PRs |
| --- | ---: |
| [dagucloud/dagu](https://github.com/dagucloud/dagu/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 15 |
| [entireio/entire-graph](https://github.com/entireio/entire-graph/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 6 |
| [firstcontributions/first-contributions](https://github.com/firstcontributions/first-contributions/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 2 |
| [Keerthanx-Reddy/HypeFoge](https://github.com/Keerthanx-Reddy/HypeFoge/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 2 |
| [Create-Node-App/cna-templates](https://github.com/Create-Node-App/cna-templates/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 1 |
| [open-jarvis/OpenJarvis](https://github.com/open-jarvis/OpenJarvis/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 1 |

| My repositories | Merged PRs |
| --- | ---: |
| [Afnan-0206/IsoCheck](https://github.com/Afnan-0206/IsoCheck/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 40 |
| [Afnan-0206/FieldNote](https://github.com/Afnan-0206/FieldNote/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 10 |
| [Afnan-0206/nammafix-ai](https://github.com/Afnan-0206/nammafix-ai/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 8 |
| [Afnan-0206/clarify-by-examples](https://github.com/Afnan-0206/clarify-by-examples/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 7 |
| [Afnan-0206/ganesha](https://github.com/Afnan-0206/ganesha/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 2 |
| [Afnan-0206/Kavach](https://github.com/Afnan-0206/Kavach/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206) | 1 |

The issue count includes distinct public issues that are currently closed and linked for closure by my merged PRs. A PR can link several issues or none.

</details>

**Latest external merges**

- [dagucloud/dagu #5372](https://github.com/dagucloud/dagu/pull/5372) · 2026-12-22
- [dagucloud/dagu #5371](https://github.com/dagucloud/dagu/pull/5371) · 2026-12-22
- [dagucloud/dagu #5375](https://github.com/dagucloud/dagu/pull/5375) · 2026-12-22
<!-- activity:end -->

[External merges](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Amerged+-user%3AAfnan-0206&type=pullrequests) · [Open external PRs](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Aopen+-user%3AAfnan-0206&type=pullrequests) · [Hourly refresh](scripts/refresh.py)
