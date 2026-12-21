<h1 align="center"><img src="assets/header.svg" alt="Afnan B.R. — Systems Engineer and AI Product Builder in Bengaluru, India" width="100%"></h1>

<p align="center">
  <a href="https://afnan-portfolio-eta.vercel.app/"><b>Portfolio ↗</b></a> &nbsp; · &nbsp;
  <a href="https://afnan-portfolio-eta.vercel.app/afnan-br-resume.pdf"><b>Résumé PDF</b></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/afnan-391912363"><b>LinkedIn</b></a> &nbsp; · &nbsp;
  <a href="mailto:brafnan26@gmail.com"><b>Email</b></a>
</p>

I build tools that help engineers answer two questions. **What went wrong under load? How can we reproduce it?** My projects range from database isolation checks to measuring how long people wait for an AI response.

## Open source

<!-- activity:start -->
![12 merged PRs across 5 external repositories, 16 open PRs, 29 stars on original repositories](assets/activity.svg)

**Recently merged**

- [entireio/entire-graph #441](https://github.com/entireio/entire-graph/pull/441) · 2026-12-21
- [entireio/entire-graph #444](https://github.com/entireio/entire-graph/pull/444) · 2026-12-20
- [entireio/entire-graph #443](https://github.com/entireio/entire-graph/pull/443) · 2026-12-20
<!-- activity:end -->

[All merged PRs](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Amerged+-user%3AAfnan-0206&type=pullrequests) · [Open PRs](https://github.com/search?q=author%3AAfnan-0206+is%3Apr+is%3Apublic+is%3Aopen+-user%3AAfnan-0206&type=pullrequests) · [How the numbers update](scripts/refresh.py)

### Changes worth a closer look

- **[Entire Graph](https://github.com/entireio/entire-graph/pull/446)** · Fixed usage reporting for sessions that cross a time boundary. The report counts calls within the requested window instead of counting the entire session. [More merged work](https://github.com/entireio/entire-graph/pulls?q=is%3Apr+author%3AAfnan-0206+is%3Amerged)
- **[Dagu](https://github.com/dagucloud/dagu/pull/5377)** · Reproduced a race where two workflow runs could claim the same ID. Proposed a shared lock and a regression test using two independent repositories. [Queue recovery PR](https://github.com/dagucloud/dagu/pull/5375)
- **[OpenJarvis](https://github.com/open-jarvis/OpenJarvis/pull/1321)** · Fixed a layout collision that obscured the approval bell.

<details>
<summary><b>How I tested the Dagu race</b></summary>

Two separate stores hold persistent and temporary runs. Each could check the other store, see the ID was free, then create a run before its peer finished.

I started both requests together against the same directories. Both succeeded in three consecutive runs. With the proposed lock around the lookup and creation, five test rounds passed. The test requires one success and one duplicate-ID error.

[Read the regression test and patch](https://github.com/dagucloud/dagu/pull/5377/files)

</details>

More contributions · [Prometheus client metrics](https://github.com/prometheus/client_js/pull/857) · [Create Node App onboarding](https://github.com/Create-Node-App/cna-templates/pull/331)

## Selected projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Afnan-0206/IsoCheck"><img src="assets/isocheck.svg" width="100%" alt="IsoCheck · C++20 and PostgreSQL"></a>
<p>Finds isolation anomalies in concurrent SQL transactions and shows the cycle of reads and writes behind each failure.</p>
<a href="https://isocheck.pages.dev/#/playground"><b>Try the playground ↗</b></a> · <a href="https://github.com/Afnan-0206/IsoCheck">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Afnan-0206/inferLoad"><img src="assets/inferload.svg" width="100%" alt="InferLoad · Python and FastAPI"></a>
<p>Tests how an LLM server handles concurrent requests. Separates the wait for the first token from delays between tokens.</p>
<a href="https://github.com/Afnan-0206/inferLoad"><b>Explore the benchmarks ↗</b></a>
</td>
</tr>
<tr>
<td valign="top">
<a href="https://github.com/Afnan-0206/BizPilot"><img src="assets/bizpilot.svg" width="100%" alt="BizPilot AI · Customer message to invoice"></a>
<p>Turns a customer inquiry into an invoice by extracting order details, checking prices and drafting the document.</p>
<a href="https://biz-pilot.vercel.app/"><b>Open demo ↗</b></a> · <a href="https://github.com/Afnan-0206/BizPilot">Code</a>
</td>
<td valign="top">
<a href="https://github.com/Afnan-0206/FieldNote"><img src="assets/fieldnote.svg" width="100%" alt="FieldNote · React and Ollama"></a>
<p>A nature journal that stores observations on your device. Turn rough notes into structured entries with a local or hosted model.</p>
<a href="https://fieldnote-byg.pages.dev/"><b>Start a journal ↗</b></a> · <a href="https://github.com/Afnan-0206/FieldNote">Code</a>
</td>
</tr>
</table>

<details>
<summary><b>Four more builds</b> · payments, multiplayer and civic tech</summary>

- [Setu](https://github.com/Afnan-0206/setu-reconcile) matches payment records to invoices and explains ambiguous matches.
- [Recoup](https://github.com/Afnan-0206/recoup) diagnoses failed payments and suggests when to retry.
- [Cortex](https://github.com/Afnan-0206/Cortex) pairs players for live memory and logic challenges.
- [NammaFix AI](https://github.com/Afnan-0206/nammafix-ai) maps civic reports onto a 3D view of city wards.

</details>

## Tools I work with

**Systems** · Go, C++20, Python, PostgreSQL<br>
**Applications** · TypeScript, React, React Native, FastAPI, Node.js<br>
**Infrastructure** · Docker, GitHub Actions, Cloudflare Workers, Ollama
