<p align="center">
  <img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/hero.svg" width="100%" alt="Soumya Vinod. I build AI that has to show its evidence. Full-stack and AI/ML developer, final-year MCA, Mumbai.">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/soumya-vinod/"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-linkedin.svg" height="40" alt="LinkedIn"></a>
  <a href="https://caseiq-web.vercel.app"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-caseiq.svg" height="40" alt="Try CaseIQ"></a>
  <a href="https://apaar-integrity-platform.vercel.app"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/link-apaar.svg" height="40" alt="Try APAAR Integrity"></a>
</p>

I'm Soumya, a final-year MCA student at VESIT, Mumbai. I like problems where a confident wrong answer does real damage: law, disaster warnings, student records. So most of what I build has a model doing the reading and writing, and plain code checking it before anyone sees the result.

## Case files

Click a card to open the code. Commit counts and dates come straight from GitHub.

<p align="center">
  <a href="https://github.com/Soumya-Vinod/CaseIQ"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/card-caseiq.svg" width="400" alt="CaseIQ. Answers Indian criminal law questions from the Acts, and cites the section."></a>
  <a href="https://github.com/Soumya-Vinod/Tempest"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/card-tempest.svg" width="400" alt="Tempest. Shows which roads and hospitals a cyclone will cut off, before it lands."></a>
  <a href="https://github.com/Soumya-Vinod/Armavour"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/card-armavour.svg" width="400" alt="Armavour. Tests whether AI shopping agents get fooled by illegal dark patterns."></a>
  <a href="https://github.com/chinmay161/HeatPath"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/card-heatpath.svg" width="400" alt="HeatPath. Walking routes that pick the shade over the shortest road."></a>
  <a href="https://github.com/Soumya-Vinod/apaar-integrity-platform"><img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/card-apaar.svg" width="400" alt="APAAR Integrity Platform. Catches over-admission and duplicate students across colleges."></a>
</p>

Open a file for the details.

<details>
<summary><b>CaseIQ</b>: how it avoids making up law</summary>
<br>

It searches the full text of the BNS, BNSS, BSA, IPC and CrPC, and writes the answer only from the sections it found. Any cited section that doesn't exist, or wasn't retrieved for that question, is removed. If nothing relevant turns up, it says so and points to free legal aid.

- **My part:** the backend and retrieval, in a team of three
- **Checked with:** a golden set of questions, plus a held-out set kept away from development
- **Recognition:** runner-up, Prakalp Pradarshanam (VESIT MCA project showcase), 2026
- **Built with:** FastAPI, PostgreSQL with pgvector, Groq, React, TypeScript

[Live site](https://caseiq-web.vercel.app) | [Code](https://github.com/Soumya-Vinod/CaseIQ)
</details>

<details>
<summary><b>Tempest</b>: a hospital flagged 24 hours before it was cut off</summary>
<br>

A replay of Cyclone Amphan over 29 blocks of South 24 Parganas, from 72 hours out to landfall. In the replay, Gosaba Rural Hospital is flagged as about to be cut off 24 hours before the storm does it. Gemini drafts the warnings in English, Bengali and Hindi, but every number comes from the engine, and a named official approves each one.

- **My part:** exposure, impact, risk scoring, advisories and dispatch, in a team of two
- **Built for:** Build with AI: Code for Communities 2.0
- **Built with:** FastAPI, GeoPandas, NetworkX, Google Earth Engine, Gemini, React, MapLibre, deck.gl

[Code](https://github.com/Soumya-Vinod/Tempest)
</details>

<details>
<summary><b>Armavour</b>: can a dark pattern fool an AI agent?</summary>
<br>

A benchmark based on the dark patterns India's consumer protection authority listed in 2023. AI agents shop on test sites that use tricks such as sneaking an item into the basket, at different strengths, in English, Hindi and Hinglish. The page itself records whether the agent was deceived.

- **My part:** the test sites, the legal spec, the analysis and the paper
- **Built with:** React, TypeScript, Playwright, PostgreSQL, Python

[Code](https://github.com/Soumya-Vinod/Armavour)
</details>

<details>
<summary><b>APAAR Integrity Platform</b>: matching students without seeing their names</summary>
<br>

Colleges upload admissions against their approved seats, and going over opens a review case. Duplicates across colleges are found by comparing encoded records, so raw identities are never shared. The audit log is hash-chained: edit one record and the chain shows where it broke. The demo runs on synthetic data.

- **My part:** backend, database and API contracts, in a team entry for Smart India Hackathon 2026 (PS 26263)
- **Built with:** FastAPI, Supabase, scikit-learn, React, TypeScript

[Live site](https://apaar-integrity-platform.vercel.app) | [Code](https://github.com/Soumya-Vinod/apaar-integrity-platform)
</details>

<details>
<summary><b>HeatPath</b>: the cooler way to walk there</summary>
<br>

Walking directions that weigh shade, heat and air quality instead of only distance, with each stretch of the route coloured by how shaded it is.

- **My part:** the Expo / React Native app, with [@chinmay161](https://github.com/chinmay161) on the routing backend
- **Built with:** React Native, Expo, FastAPI, PostGIS, OpenStreetMap

[Code](https://github.com/chinmay161/HeatPath)
</details>

## On the shelf

One book for each tool found in my repos. The taller the book, the more repos use it.

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/shelf.svg" width="100%" alt="A bookshelf of the languages, frameworks and tools used in my GitHub repos.">

## The garden

Every day of the last year is a plant, and busy days flower. It keeps growing as I commit.

<img src="https://raw.githubusercontent.com/Soumya-Vinod/Soumya-Vinod/output/garden.svg" width="100%" alt="My GitHub contributions over the last year, drawn as a garden with a rabbit hopping past.">
