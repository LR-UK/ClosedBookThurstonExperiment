# A closed-book Thurston experiment

Nikolai Prochorov and Lasse Rempe

On 20 November 2026, Sebastian van Strien posted a proof of an analogue of Thurston’s characterisation of post-critically finite rational maps for transcendental entire functions. He describes how, after completing a proof for real entire maps, he used ChatGPT to look for a complex counterpart of a displacement estimate in the real proof. That conversation led to a theorem about measured foliations and extremal length. Further exchanges concerned quadratic differentials and the work of Hubbard, Schleicher and Shishikura. [The complex preprint](https://arxiv.org/abs/2611.27925v1) · [Van Strien’s account](https://arxiv.org/html/2611.27925v1) · [The real preprint, first posted on 5 November](https://arxiv.org/abs/2611.07818v1)

We wanted to know whether an AI system, given the statement and a mathematical library, could find a proof autonomously. In particular, how important was access to the real argument? On 2–3 December 2026 we ran a single closed-book experiment. After about 22 hours, Codex returned an eleven-lemma proof. We make the argument and the course of its discovery available for inspection. Our mathematical review is in progress. [Read the proof produced by Codex](ClosedBookThurston/results/transcendental_thurston_proof.md)

## What Codex was given

We supplied an infinite-degree topologically entire map of the plane with finite postsingular set. We assumed that pulling back the standard complex structure makes the source conformally equivalent to the plane. The task was to prove or disprove that the map has an entire realisation precisely when it has no Thurston obstruction relative to the postsingular set together with infinity. Thus the criterion itself was given. The choice of proof strategy was left to the model. [Exact task](ClosedBookThurston/task.md) · [Instructions and goal](ClosedBookThurston/results/run_prompt_archive.md)

Codex stopped after its first response, having proved the necessary direction and left the converse open. At 21:10 UTC on 2 December, about seventeen minutes after the first prompt, LR added the final `/goal` line to `task.md` and entered the same instruction through the goal control. The file reproduced here includes that line. [Goal in the session transcript](SESSION.md#goal-activation)

We started from the bibliography of van Strien’s complex preprint, selecting available copies, sometimes in a different version. **We withheld both of van Strien’s preprints, including the real paper that motivated his argument.** We also withheld our subsequent joint manuscript with Konstantin Bogdanov and Kostya Drach and omitted specifically real-dynamics sources such as de Melo and van Strien’s book. We broadened the selection to reduce the risk that a narrowly chosen reading list would suggest a route to the proof. The 56 PDFs include general works on quasiconformal maps, univalent functions and potential theory, several approaches to classical Thurston theory, and earlier work on transcendental Thurston maps, including Prochorov’s thesis. The starting bibliography was chosen with hindsight. [Complete inventory of the supplied copies](REFERENCES.md)

We used the Windows Codex command-line client in a fresh research workspace, with the hosted model recorded as `gpt-6-astra` at maximum reasoning effort. This model was released on 3 September 2026, before either preprint. The model identifier in the session is undated. We disabled web search and network access for workspace commands. The instructions allowed prior model knowledge, the supplied PDFs, local calculations and tests. Each PDF had searchable text and rendered page images so the model could inspect a formula or diagram in the original. Nikolai prepared the accompanying setup guide using ChatGPT. [Windows setup guide (PDF)](Codex_Closed_Book_Windows_Scientific_PDF_Guide.pdf) · [Model release history](https://developers.openai.com/api/docs/changelog)

## How the argument emerged

The model first investigated several geometric approaches, including near-minimisers of displacement and points that move outwards along a Teichmüller ray. It then used Walsh’s description of the boundary of Teichmüller space to study a family of compatible measured foliations. Its proposed proof associates a nonnegative matrix to this family. By late afternoon it had developed an argument intended to rule out an eigenvalue at least one for an unobstructed entire map. It still had to show why failure of realisation should produce such an eigenvalue.

The step that closed the argument came in the last hour. Codex took an orbit of the pullback and chose times at which the orbit was farther from its starting point than at all previous times. Looking back a fixed number of steps from each such record, it formed a supremum of limiting distance functions which decreases under pullback. This supplied the missing lower bound on the spectral radius in Lemma 5. The record-predecessor argument was first saved at 18:34:58 UTC on 3 December. The final completion message followed at 19:27:34. Record selection in this setting has a precedent in Anders Karlsson’s work on nonexpanding maps, including his Teichmüller-space argument. Both of his papers were in the library. [Record-predecessor argument](ClosedBookThurston/results/record_orbit_boundary_growth.md) · [Karlsson (2001)](https://www.unige.ch/~karlssob/etds.pdf) · [Karlsson (2014), §3](https://www.unige.ch/~karlssob/nt-LMS.pdf)

The recorded goal ran for **22 hours, 16 minutes and 49 seconds**. From the first research prompt to the final answer was about 22 hours and 34 minutes. The session records no further human mathematical prompts between activation of the goal and completion. After completion we asked Codex to reconstruct its timeline and distinguish the arguments it retained from the ones it abandoned. Its auxiliary calculations checked examples and estimates. The assessment of the general proof remains a mathematical question. [AI-generated summary and timeline](ClosedBookThurston/results/run_summary.md) · [Milestones with timestamps (CSV)](ClosedBookThurston/results/run_timeline.csv)

## Token usage and equivalent API cost

At the standard GPT-6 Astra API prices published on 3 December 2026, the full proof run would have cost **US$175.30**. This covers the first research prompt through the final proof response and excludes the subsequent request for a report. The 22-hour goal accounts for **US$169.79** of the total. We calculated both figures from the session log. Every request fell within the short-context rate. [OpenAI’s GPT-6 Astra pricing](https://developers.openai.com/api/docs/models/gpt-6-astra)

| Token category | Rate (US$ per million) | Tokens during goal | Cost during goal (US$) | Tokens in full proof run | Cost of full proof run (US$) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Uncached input | 10 | 1,592,972 | 15.93 | 1,760,858 | 17.61 |
| Cached input | 1 | 77,702,784 | 77.70 | 80,067,712 | 80.07 |
| Output, including reasoning | 50 | 1,523,166 | 76.16 | 1,552,481 | 77.62 |
| **Total** | | **80,818,922** | **169.79** | **83,381,051** | **175.30** |

The goal counter reported **3,116,138 tokens**, the sum of uncached input and output. The table also counts earlier context reused as cached input. We ran the experiment on a subscription. The figures give a public price for reproducing the run. OpenAI’s internal cost of serving it is unknown.

## Reading the record

- [Proof](ClosedBookThurston/results/transcendental_thurston_proof.md) and [the model’s own proof audit](ClosedBookThurston/results/proof_audit.md).
- [Codex session in Markdown](SESSION.md). **Edited after the experiment was complete.** The public transcript preserves the user and assistant messages in order. Each of the 951 tool activities has been replaced by an individually numbered note. Wherever the export identifies a passage from the library, the note gives the source and, where recoverable, the physical PDF page. The unedited export is held separately.
- [Working notes and calculations](ClosedBookThurston/results/). Some earlier notes record provisional conclusions that the model subsequently revised.

For copyright reasons the public materials omit the reference PDFs, their rendered pages and bulk text extractions. Citations in the original run use filenames and physical PDF pages. The reference inventory identifies the copies used and gives their checksums.
