![Afnan B.R. in Bengaluru, India. A green and yellow auto passes the skyline at sunset.](assets/bengaluru.png)

# Hey, I'm Afnan B.R.

**Computer Science (AI & ML) student · Backend, systems and reliable AI**

I write Go, C++ and Python, with TypeScript and React for the interfaces that make systems usable. I’m interested in what happens when software is under pressure: race conditions, concurrent transactions, inference latency and fair resource allocation.

[Portfolio](https://afnan-portfolio-eta.vercel.app/) · [Résumé](https://afnan-portfolio-eta.vercel.app/afnan-br-resume.pdf) · [LinkedIn](https://www.linkedin.com/in/afnan-391912363) · [Email](mailto:brafnan26@gmail.com)

## Selected engineering projects

| Project | What it explores | Try it |
| --- | --- | --- |
| **[InferLoad](https://github.com/Afnan-0206/inferLoad)** | Measure first-token latency, throughput and failures as concurrent inference requests increase. | [Mock benchmark demo](https://inferload.onrender.com/) |
| **[IsoCheck](https://github.com/Afnan-0206/IsoCheck)** | Find SQL transaction isolation anomalies by analysing concurrent read/write histories. | [Interactive playground](https://isocheck.pages.dev/#/playground) |
| **[FairLane](https://github.com/Afnan-0206/FairLane)** | Compare FIFO, round-robin and token-aware scheduling in a reproducible Go-based LLM-serving simulator. | [Run locally](https://github.com/Afnan-0206/FairLane#start-here--interactive-workbench) |

## Open-source contributions

I enjoy finding reproducible edge cases, writing regression tests and making fixes easier to review.

- **[Dagu](https://github.com/dagucloud/dagu/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206)** · <!-- dagu:start -->15<!-- dagu:end --> merged PRs. Fixed [nested browser-step artifact collisions](https://github.com/dagucloud/dagu/pull/5373), [download waiting](https://github.com/dagucloud/dagu/pull/5369), and added an [editable full-screen YAML buffer](https://github.com/dagucloud/dagu/pull/5367).
- **[Entire Graph](https://github.com/entireio/entire-graph/pulls?q=is%3Apr+is%3Amerged+author%3AAfnan-0206)** · <!-- entire:start -->6<!-- entire:end --> merged PRs. [Corrected usage reporting](https://github.com/entireio/entire-graph/pull/446) so sessions crossing a time boundary count only calls inside the requested range.
- **[OpenJarvis](https://github.com/open-jarvis/OpenJarvis/pull/1321)** · Fixed a frontend layout collision that hid the approval bell.

[**View all merged external PRs →**](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Amerged+-user%3AAfnan-0206&type=pullrequests)

<details>
<summary>From the bug diary: two loops, one overwritten report</summary>

In Dagu, every iteration of a browser step wrote to the same `write-gate.json`. Even the inner loop’s index could leave two different items called `inner[0]`. The [merged fix](https://github.com/dagucloud/dagu/pull/5373) uses the full path so `outer[0]/inner[0]` and `outer[1]/inner[0]` keep separate reports.

Another [merged fix](https://github.com/dagucloud/dagu/pull/5377/files) puts the root-run ID check and creation under one lock across the temporary and regular stores.

</details>

## More things you can try

- **[Clarify by Example](https://github.com/Afnan-0206/clarify-by-examples)** · Turn ambiguous requirements into concrete examples and acceptance tests. [Try both CSV export rules](https://afnan-0206.github.io/clarify-by-examples/).
- **[BolKhata](https://github.com/Afnan-0206/BolKhata)** · A multilingual voice ledger for kirana shops. [Demo](https://bolkhata.pages.dev/).
- **[NammaFix](https://github.com/Afnan-0206/nammafix-ai)** · An interactive, browser-only civic reporting prototype; create demo reports and follow their resolution workflow. [Try it](https://nammafix-ai.vercel.app/).

<details>
<summary>Other projects</summary>

- [FieldNote](https://github.com/Afnan-0206/FieldNote) · Browser-local nature journal with optional AI inference. [Demo](https://fieldnote-byg.pages.dev/).
- [BizPilot](https://github.com/Afnan-0206/BizPilot) · Turns a customer message into an itemised invoice. [Demo](https://biz-pilot.vercel.app/).
- [Setu](https://github.com/Afnan-0206/setu-reconcile) · Matches payment records to invoices and explains ambiguous matches.
- [Cortex](https://github.com/Afnan-0206/Cortex) · Memory and logic challenges.

</details>

## Engineering activity

Generated activity snapshots can lag behind the live GitHub search links.

<!-- activity:start -->
#### Contributions to other repositories

![27 merged PRs across 6 external repositories, 1 open PRs, 33 stars on original repositories](assets/activity.svg)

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

<details>
<summary>Combined public GitHub activity (including my own repositories)</summary>

<!-- merge-summary:start -->
[**95 merged PRs**](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Amerged&type=pullrequests) across **12 public repositories** · **26 linked issues closed**
<!-- merge-summary:end -->

</details>

[Open external PRs](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Aopen+-user%3AAfnan-0206&type=pullrequests) · [How the activity refresh works](scripts/refresh.py)
