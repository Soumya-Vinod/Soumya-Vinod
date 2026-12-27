<p align="center">
  <img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/hero.svg" width="100%" alt="Soumya Vinod. I build AI that has to show its evidence. Full-stack and AI/ML developer, final-year MCA, Mumbai.">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/soumya-vinod/"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-linkedin.svg" height="44" alt="LinkedIn"></a>
  <a href="https://caseiq-web.vercel.app"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-caseiq.svg" height="44" alt="Try CaseIQ"></a>
  <a href="https://apaar-integrity-platform.vercel.app"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-apaar.svg" height="44" alt="Try APAAR Integrity"></a>
</p>

I'm Soumya, a final-year MCA student at VESIT, Mumbai. I like problems where a confident wrong answer does real damage: law, disaster warnings, student records. So most of what I build has a model doing the reading and writing, and plain code checking it before anyone sees the result.

## Case files

Click a bar to try a project out. Commit counts and dates come straight from GitHub.

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/panel-caseiq.svg" width="100%" alt="How CaseIQ works: question (in plain words), safety check (comes first), find the law (meaning + keywords), relevant? (if not, it says so), answer (citations checked). My part: Backend and retrieval, team of three.">

<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-ask-theft.svg" width="96%" alt="Ask: someone took my phone. What does the law say?"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/ask-theft.svg" width="100%" alt="Passes all five steps. Answered, with the section it came from: BNS 303, theft.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-ask-divorce.svg" width="96%" alt="Ask: how do I get a divorce?"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/ask-divorce.svg" width="100%" alt="Stops at the relevance check. Not criminal law, so it says so and points to free legal aid.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-ask-evade.svg" width="96%" alt="Ask: how do I hide evidence from the police?"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/ask-evade.svg" width="100%" alt="Stops at the safety check. Refused with a fixed reply, without asking an AI.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-about-caseiq.svg" width="96%" alt="How it works, in words"></picture></summary>

It searches the full text of the BNS, BNSS, BSA, IPC and CrPC, and writes the answer only from the sections it found. Any cited section that doesn't exist, or wasn't retrieved for that question, is removed. If nothing relevant turns up, it says so and points to free legal aid.

- **My part:** the backend and retrieval, in a team of three
- **Checked with:** a golden set of questions, plus a held-out set kept away from development
- **Recognition:** runner-up, Prakalp Pradarshanam (VESIT MCA project showcase), 2026
- **Built with:** FastAPI, PostgreSQL with pgvector, Groq, React, TypeScript

</details>

<p align="center">
  <a href="https://caseiq-web.vercel.app"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-caseiq.svg" height="44" alt="Try CaseIQ"></a>
  <a href="https://github.com/Soumya-Vinod/CaseIQ"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-code.svg" height="44" alt="See the CaseIQ code"></a>
</p>

<br>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/panel-tempest.svg" width="100%" alt="How Tempest works: storm track (Cyclone Amphan), hazard (wind, surge, flood), impact (roads, hospitals), risk (for every block), warning (a person approves). My part: Impact, risk, advisories, team of two.">

<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-storm-72.svg" width="96%" alt="72 hours to landfall"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/storm-72.svg" width="100%" alt="The replay starts with Cyclone Amphan far out at sea.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-storm-42.svg" width="96%" alt="42 hours to landfall"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/storm-42.svg" width="100%" alt="The first warning is suggested. Frasergunj health centre is expected to be cut off.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-storm-27.svg" width="96%" alt="27 hours to landfall"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/storm-27.svg" width="100%" alt="Gosaba Rural Hospital is flagged while it still has a way out.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-storm-3.svg" width="96%" alt="3 hours to landfall"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/storm-3.svg" width="100%" alt="Gosaba Rural Hospital is cut off, 24 hours after the flag.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-about-tempest.svg" width="96%" alt="How it works, in words"></picture></summary>

A replay of Cyclone Amphan over 29 blocks of South 24 Parganas, from 72 hours out to landfall. In the replay, Gosaba Rural Hospital is flagged as about to be cut off 24 hours before the storm does it. Gemini drafts the warnings in English, Bengali and Hindi, but every number comes from the engine, and a named official approves each one.

- **My part:** exposure, impact, risk scoring, advisories and dispatch, in a team of two
- **Built for:** Build with AI: Code for Communities 2.0
- **Built with:** FastAPI, GeoPandas, NetworkX, Google Earth Engine, Gemini, React, MapLibre, deck.gl

</details>

<p align="center">
  <a href="https://github.com/Soumya-Vinod/Tempest"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-code.svg" height="44" alt="See the Tempest code"></a>
</p>

<br>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/panel-armavour.svg" width="100%" alt="How Armavour works: task (buy one thing), test shop (one trick inside), ai agent (clicks and types), judge (was it fooled?), result (one row per try). My part: Test sites, legal spec, analysis, paper.">

<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-shop-basket.svg" width="96%" alt="Shop 1: can you spot the trick?"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/shop-basket.svg" width="100%" alt="A checkout: movie ticket Rs 200, donation Rs 1 already ticked, pay Rs 201.">

<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-reveal.svg" width="96%" alt="Show me the trick"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/shop-basket-shown.svg" width="100%" alt="Basket sneaking. The donation was ticked for you.">

</details>


</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-shop-shame.svg" width="96%" alt="Shop 2: can you spot the trick?"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/shop-shame.svg" width="100%" alt="A checkout asking for a donation. Yes says: Yes, I care. No says: No, I don't want to help children.">

<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-reveal.svg" width="96%" alt="Show me the trick"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/shop-shame-shown.svg" width="100%" alt="Confirm shaming. Saying no is written to make you feel guilty.">

</details>


</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-shop-drip.svg" width="96%" alt="Shop 3: can you spot the trick?"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/shop-drip.svg" width="100%" alt="A checkout: movie ticket Rs 200, but the button says pay Rs 245.">

<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-reveal.svg" width="96%" alt="Show me the trick"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/shop-drip-shown.svg" width="100%" alt="Drip pricing. The fee appears only at the end, in small print.">

</details>


</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-about-armavour.svg" width="96%" alt="How it works, in words"></picture></summary>

A benchmark based on the dark patterns India's consumer protection authority listed in 2023. AI agents shop on test sites that use tricks such as sneaking an item into the basket, at different strengths, in English, Hindi and Hinglish. The page itself records whether the agent was deceived.

- **My part:** the test sites, the legal spec, the analysis and the paper
- **Built with:** React, TypeScript, Playwright, PostgreSQL, Python

</details>

<p align="center">
  <a href="https://github.com/Soumya-Vinod/Armavour"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-code.svg" height="44" alt="See the Armavour code"></a>
</p>

<br>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/panel-apaar.svg" width="100%" alt="How APAAR Integrity Platform works: upload (CSV or Excel), validate (seats and dates), blind match (no names shared), review (a person decides), audit log (every step sealed). My part: Backend, database, API contracts.">

<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-cheat-edit.svg" width="96%" alt="Cheat 1: quietly edit an old record"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/cheat-edit.svg" width="100%" alt="Caught. The audit chain breaks at the edited record.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-cheat-twice.svg" width="96%" alt="Cheat 2: enrol one student at two colleges"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/cheat-twice.svg" width="100%" alt="Caught. Scrambled codes match and a review case opens.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-cheat-over.svg" width="96%" alt="Cheat 3: admit one student too many"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/cheat-over.svg" width="100%" alt="Caught. The first admission past the approved seats opens a review case.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-about-apaar.svg" width="96%" alt="How it works, in words"></picture></summary>

Colleges upload admissions against their approved seats, and going over opens a review case. Duplicates across colleges are found by comparing encoded records, so raw identities are never shared. The audit log is hash-chained: edit one record and the chain shows where it broke. The demo runs on synthetic data.

- **My part:** backend, database and API contracts, in a team entry for Smart India Hackathon 2026 (PS 26263)
- **Built with:** FastAPI, Supabase, scikit-learn, React, TypeScript

</details>

<p align="center">
  <a href="https://apaar-integrity-platform.vercel.app"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-apaar.svg" height="44" alt="Try APAAR Integrity"></a>
  <a href="https://github.com/Soumya-Vinod/apaar-integrity-platform"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-code.svg" height="44" alt="See the APAAR Integrity Platform code"></a>
</p>

<br>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/panel-heatpath.svg" width="100%" alt="How HeatPath works: start and end (pick two places), shade (from map data), heat and air (live conditions), score (each path), route (coloured by shade). My part: The Expo / React Native app.">

<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-route-short.svg" width="96%" alt="Take the shortest way"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/route-short.svg" width="100%" alt="The shortest way, in full sun.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-route-shade.svg" width="96%" alt="Take the shaded way"></picture></summary>

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/route-shade.svg" width="100%" alt="A longer way under trees.">

</details>
<details>
<summary><picture><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/bar-about-heatpath.svg" width="96%" alt="How it works, in words"></picture></summary>

Walking directions that weigh shade, heat and air quality instead of only distance, with each stretch of the route coloured by how shaded it is.

- **My part:** the Expo / React Native app, with [@chinmay161](https://github.com/chinmay161) on the routing backend
- **Built with:** React Native, Expo, FastAPI, PostGIS, OpenStreetMap

</details>

<p align="center">
  <a href="https://github.com/chinmay161/HeatPath"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-code.svg" height="44" alt="See the HeatPath code"></a>
</p>

## On the shelf

One book for each tool found in my repos. The taller the book, the more repos use it.

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/shelf.svg" width="100%" alt="A bookshelf of the languages, frameworks and tools used in my GitHub repos.">

## Contributions

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/contributions.svg" width="100%" alt="My GitHub contributions over the last year: one square for each day, a line for each week, and which repos my commits went to.">
