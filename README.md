<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/hero-still.svg" />
  <img src="./assets/hero.svg" width="100%" alt="Taha Sohail, AI/ML and full-stack developer. A rotating 3D vector space in which a question retrieves its nearest passages." />
</picture>

<p align="center">
I build retrieval systems that cite their sources, and the web apps around them.
</p>

<p align="center">
<a href="https://tahasohail.me"><img src="https://img.shields.io/badge/Portfolio-0a1230?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
<a href="https://www.linkedin.com/in/taha-sohail-7b03b8320/"><img src="https://img.shields.io/badge/LinkedIn-0a1230?style=for-the-badge" alt="LinkedIn"/></a>
<a href="mailto:tahasohail85@gmail.com"><img src="https://img.shields.io/badge/Email-0a1230?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
</p>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/terminal-still.svg" />
  <img src="./assets/terminal.svg" width="100%" alt="Illustrative Sabaq AI terminal run: a syllabus question passes the confidence gate and gets a cited answer; an off-syllabus question is refused with no model call." />
</picture>

## 👨‍💻 Who I Am

```ts
const taha = {
  title: "BS Software Engineering Student @ FAST-NUCES | AI/ML Intern @ ORBIT-I",
  stack: ["React", "Next.js", "Node.js", "Express", "Python", "Django", "Flask",
          "MongoDB", "SQL Server", "PyTorch", "LangChain", "LangGraph"],
  flagshipProject: "Sabaq AI — grounded RAG tutor for Pakistani board students",
  launchedProjects: ["Sabaq AI", "Studify", "Smart Disaster Response MIS",
                      "Cybercrime Digital Evidence Integrity Management System",
                      "Ocean Route Navigator"],
  certifications: ["Google Coursera - Crash Course on Python",
                    "Teaching Assistant, Discrete Structures - FAST-NUCES"],
  status: "Interning @ ORBIT-I (AI/ML) & FlyRank | Officer @ FAST Computing Society",
  openTo: ["Open Source", "Internships", "Freelance Work", "Collaboration"]
}
```

## 🌟 Flagship Project

<div align="center">

### 📚 [Sabaq AI](https://github.com/TahaSohail-Goat/SabaqAI) — Syllabus-Grounded AI Study Companion

[![Live demo](https://img.shields.io/badge/demo-live-1BB56B?style=for-the-badge&logo=vercel&logoColor=white)](https://sabaq-ai-three.vercel.app)
[![CI](https://img.shields.io/github/actions/workflow/status/TahaSohail-Goat/SabaqAI/ci.yml?branch=main&style=for-the-badge&label=CI&color=1BB56B)](https://github.com/TahaSohail-Goat/SabaqAI/actions/workflows/ci.yml)
[![Stars](https://img.shields.io/github/stars/TahaSohail-Goat/SabaqAI?style=for-the-badge&color=1BB56B)](https://github.com/TahaSohail-Goat/SabaqAI/stargazers)
[![License](https://img.shields.io/badge/license-all_rights_reserved-1BB56B?style=for-the-badge)](https://github.com/TahaSohail-Goat/SabaqAI/blob/main/LICENSE)

</div>

A full RAG pipeline, not a chatbot wrapper: retrieval runs against the real FBISE textbook and
past-paper corpus (embedded with Jina AI, stored in Supabase pgvector), and a **confidence gate
blocks the LLM call entirely** when similarity is too low — the app says a topic isn't covered
rather than inventing an answer. On top of that: chapter-scoped quizzes graded server-side, live
mastery tracking per chapter, a deterministic day-by-day revision planner, and Urdu voice input.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/pipeline-still.svg" />
  <img src="./assets/pipeline.svg" width="100%" alt="How Sabaq AI answers: question, textbook retrieval, confidence gate, Gemini, citation check" />
</picture>

| Layer | Choice |
|---|---|
| App | Next.js 16 (App Router, Turbopack) + TypeScript + Tailwind |
| Database | Supabase — Postgres + pgvector + Auth + Storage |
| Embeddings | Jina AI `jina-embeddings-v3`, retrieval filtered by board + class + subject |
| Generation | Google Gemini, with citations validated server-side against retrieved chunks |
| Voice | Whisper via Groq (Urdu speech-to-text) |
| 3D | three.js + react-three-fiber + gsap |

**Live:** https://sabaq-ai-three.vercel.app • **Code:** https://github.com/TahaSohail-Goat/SabaqAI

## 🚀 More Projects

### Studify — AI-Powered Study Companion
Full-stack MERN study platform where students chat with their own notes via a custom RAG pipeline with local embeddings and MongoDB Atlas Vector Search, plus AI summaries, quizzes, and OCR for scanned documents. Ships secure auth (JWT + email OTP), rate limiting, per-user data isolation, and multi-provider LLM failover.

<details>
<summary>Stack</summary>
<br/>

| Layer | Technology |
|---|---|
| Frontend | React |
| Backend | Node.js, Express |
| Database | MongoDB Atlas (Vector Search) |
| AI/ML | Local RAG, OCR, Multi-provider LLM failover |
| Auth | JWT, Email OTP |

</details>

**Live:** https://studify-six.vercel.app • **Code:** https://github.com/TahaSohail-Goat/Studify

### Smart Disaster Response MIS
Full-stack disaster management information system with role-based dashboards, real-time coordination, SQL Server triggers, and ACID transactions.

<details>
<summary>Stack</summary>
<br/>

| Layer | Technology |
|---|---|
| Frontend | Next.js |
| Backend | Node.js, Express.js |
| Database | SQL Server |
| Features | RBAC Dashboards, Triggers, ACID Transactions |

</details>

**Code:** https://github.com/TahaSohail-Goat/SmartDisasterResponseMIS

### Cybercrime Digital Evidence Integrity Management System
Desktop evidence management system with SHA-256 tamper detection, immutable chain-of-custody logs, a state-machine workflow, and RBAC for three investigative roles.

<details>
<summary>Stack</summary>
<br/>

| Layer | Technology |
|---|---|
| Application | Java, JavaFX |
| Database | SQL Server |
| Security | SHA-256 Integrity Verification, Chain-of-Custody Logs |

</details>

**Code:** https://github.com/TahaSohail-Goat/CDIEM

### Ocean Route Navigator
Maritime route planner using Dijkstra's and A* algorithms, built with custom priority queues and graph data structures.

<details>
<summary>Stack</summary>
<br/>

| Layer | Technology |
|---|---|
| Language | C++ |
| Library | SFML |
| Algorithms | Dijkstra's, A* Search |

</details>

**Code:** https://github.com/TahaSohail-Goat/SeaRoute-Navigator

## 🛠 Tech Stack

**Languages**
<br/>
<img src="https://skillicons.dev/icons?i=js,ts,py,java,cpp,cs,c" alt="JavaScript, TypeScript, Python, Java, C++, C#, C"/>

**Frontend**
<br/>
<img src="https://skillicons.dev/icons?i=react,nextjs,tailwind,vite,html,css" alt="React, Next.js, Tailwind, Vite, HTML, CSS"/>

**Backend**
<br/>
<img src="https://skillicons.dev/icons?i=nodejs,express,django,flask" alt="Node.js, Express, Django, Flask"/>

**AI / Database**
<br/>
<img src="https://skillicons.dev/icons?i=pytorch,mongodb,sqlite,supabase" alt="PyTorch, MongoDB, SQLite, Supabase"/>

*Also working with: SQL Server, LangChain, LangGraph, Scikit-learn, Pandas*

**Dev Tools**
<br/>
<img src="https://skillicons.dev/icons?i=git,github,docker,vscode,postman" alt="Git, GitHub, Docker, VS Code, Postman"/>

## 📈 GitHub Activity

<img src="./profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="3D calendar of my GitHub contributions"/>

<p align="center">
<img src="./profile/stats.svg" height="165" alt="GitHub statistics"/>
<img src="./profile/top-langs.svg" height="165" alt="Most used languages"/>
</p>

<p align="center">
<img src="https://streak-stats.demolab.com?user=TahaSohail-Goat&theme=nord&border=38bdf8" alt="Contribution streak"/>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TahaSohail-Goat/TahaSohail-Goat/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TahaSohail-Goat/TahaSohail-Goat/output/github-contribution-grid-snake.svg" />
  <img alt="A snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/TahaSohail-Goat/TahaSohail-Goat/output/github-contribution-grid-snake.svg" width="100%" />
</picture>
