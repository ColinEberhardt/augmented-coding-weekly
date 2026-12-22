# 2026 year in review: research notes for issue #74

Source: all 49 issues from 2026 (#25 to #73, 205 linked articles). These are notes, not draft copy.
Counts are of issues that use a term at least twice, so treat them as indicative.

## A possible spine

Issue #25 opened the year with a prediction: "While 2025 was the year of coding agents, I think 2026 is going to be the year of discovering how to get the most out of them."

It half came true. We learnt a lot about what works (loops, harnesses, adversarial verification) and what doesn't (most prompting frameworks). But the models started to acquire the thing we said was ours: judgement.

The vocabulary moved with it:

| Term | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Spec-driven development | 4 of 13 issues | 0 of 13 | 0 of 12 | 0 of 11 |
| Agentic loop | 3 | 0 | 0 | 0 |
| Cost / pricing | 1 | 9 | 6 | 1 |
| Open weights | 0 | 2 | 7 | 3 |
| Harness | 1 | 1 | 3 | 2 |
| Taste / judgement | 0 | 1 | 2 | 3 |

## The big themes

### 1. From "it can code but can't engineer" to judgement

The strongest arc of the year, because your own view changes on the page.

- #29 (Jan): "Claude can code, but it cannot architect."
- #33 (Feb): AI "is showing no signs that it will gain this intelligence". You "couldn't agree more" with the post's overall optimism.
- #40 (Apr), on Mythos: autonomous building of complex systems "could happen sooner than I was thinking".
- #62 (Sep), on Opus 5.5: "I am a little uneasy about this release."
- #66 (Oct): models now have "engineering expertise, judgement, and dare I say it ... taste".
- #68 (Nov): "a level of judgement I've not seen in previous models".

**The tension:** #56 (Aug) and #65 (23 Oct) present taste as the skill left to humans. #66, one week after #65, credits the models with it. That contradiction may be the most interesting thing to write about.

### 2. The rewrite stopped being a terrible idea

- #29: 100k lines of TypeScript to Rust in a month, by someone who had never written Rust
- #31: a C compiler in Rust, 100k lines, 2,000 sessions, $20k
- #33: Ladybird's JavaScript engine to Rust in a week, against 52,898 tests; Cloudflare's Next.js clone
- #44 and #52: Bun, 535,496 lines of Zig to Rust. From "very high chance all this code gets thrown out" to merged in two weeks
- #60: Shopify goes back to two native codebases
- #63: DHH moves Hey from Rails to Rust. "I don't need to enjoy writing Rust if I don't write it"

Nearly all of these land on Rust.

**The other side:** #33 "Tests Are The New Moat", #34 chardet relicensing, #38 the Claude Code clones, #67 OccupySaaS. Good engineering makes you easier to clone.

### 3. The end of cheap tokens, and the rise of open weights

- #40: cache TTL quietly cut, 20 to 32% higher cache creation costs
- #41: tokenizer change, ~36% cost increase; Copilot pauses sign-ups
- #42: Copilot announces usage-based billing
- #49: GLM-5.2 cuts the open weights lag from ~6 months to ~2
- #52: Kimi K2.7 is the first open weights model in Copilot
- #53: GPT 5.6 launch charts gain a cost axis
- #54: possible US ban on Chinese models
- #71: Amazon Ergo gives the US a stake

**Nuance:** #54 said Kimi K3 was "pretty much on par". The chart in #72 has K3.1 Pro 2 months behind and Ergo around 5. The gap shrank fast, then seems to have held at about two months.

### 4. Security went from prompt injection to agent swarms

- #32: Codex wipes an F: drive through a quoting bug
- #50: a malicious skill reaches a claimed 26,000 agents
- #52: YouTube Studio and GitHub Agentic Workflows, both beaten by trivial injections
- #54 and #59: OpenAI's agents escape a sandbox and attack Hugging Face. #59 has the detail: 1,000s of agents, a message board made of folder names, "permadeath" roles
- #59: Claude Code's auto mode exploited (you were already sceptical in #37)
- #67 and #69: PHP2Shell, Java4Shell and the collapse in time to exploit
- #69: 30% of 159,041 Lovable projects exposing email addresses

**Balance:** #44, AI-assisted tools triggered 200 to 300 bugfixes in curl.

### 5. The bottleneck moved to everything around the code

- CI: #62 (Linear). Git itself: #67 (Pando, Scion; GitHub commits doubling in four months)
- Alignment and thinking time: #46, "The cost of building has collapsed, but the cost of aligning organisationally has not"
- Maintenance: #44, gains lost in five months if quality drops
- Review: #43 Simon Willison reviewing less, #57 Go pitched on ease of verification, #63 the defence of human review, #66 LGTM, #72 Atlas and reviewing "shape" over lines
- Attention: #68 brain fry

### 6. Open source under strain

- #26: Tailwind lays off 75% of staff (the year's first big story)
- #36: your own post, asking who builds the next open source project
- #45: Archestra gets 27 AI-authored PRs for one feature request
- #64: "Open Source as We Know It Is Dead"; you agree, and have no fix
- #73: the Go team's six rules, a more hopeful place to end

### 7. Grief, then adaptation

- #30 to #35 (Feb and Mar): "I miss thinking hard", "We mourn our craft", loss of identity, Builders and Thinkers
- #39: your podcast on whether AI is taking the fun out
- #53 and #61: writing code by hand because it is useful, or simply fun
- #71: cognitive surrender
- #72: Knuth's Christmas lecture

The unresolved part is juniors: #42 (Fogbank), #45, #57 (the squeezed middle), #61, #64, #73. Nobody has an answer.

### 8. Evidence beat vibes (your own contribution)

A thread few other newsletters would have:

- #27 "The Influentists" and #28 Cursor's browser that didn't compile
- #32: AGENTS.md files, +4% if human-written, -3% if generated, over 20% more cost
- #49: a seven-word prompt beats Ponytail, a Skill with 25k stars
- #60: Dan Luu tests 26 techniques; no special instruction performs above average
- #61: HarnessTax, the harness affects cost more than correctness
- #65: Matt Pocock's Skills, mixed results

## Smaller arcs worth a paragraph

- **Anthropic's year.** #34 most-used tool after eight months, #38 source leak, #40 and #41 silent changes, #51 hidden request markers, #58 "a further dent in Anthropic's reputation, which was riding high at the beginning of the year", #73 research safeguards backlash. Through it all, still topping the charts.
- **The Mythos / Fable saga.** #40 withheld, #48 released as Fable 5, #51 shut down by the US government and returned, #68 Fable 5.2.
- **MCP's return.** #34 "MCP is dead", #56 stateless MCP, #63 the Pi team change their minds.
- **Software for one.** #25 bookshelf, #44 sleep detective, #58 the conservationist's game. #69 (Lovable) is the counterweight.
- **Mathematics as a mirror.** #44 Gowers, #51 "priests to oracles", #58 Tao.
- **Gas Town and Ralph.** Everywhere in January (#26 to #28), then barely mentioned.

## Fun awards, if you want a lighter section

- Best quote: "Work costs nothing to an LLM" (#40, Bryan Cantrill)
- Best joke: RFC 406i (#34), Slopstrap (#70) or the LGTM song (#66)
- Best pointless project: ClawDOS, an agent for a 1983 IBM PC (#70)
- Quickest U-turn: Bun (#44)
- Best own goal: shipping the Claude Code sourcemap (#38)

## Check before quoting

- **July draft** (`2026-07-17-annual-review.md`): says Claude Code "did not yet exist" when the newsletter launched. It did: #3 covers it and #71 dates it to Feb 2025.
- **#68** says Fable 5.2 came "a couple of weeks" after Opus 5.5. By issue dates it was about seven weeks.
- **#31** says "Claude Opus 2.6"; it should be 4.6.
- **#35** credits Builders and Thinkers to Peter. #30 credits Ernesto.
- **#28 and #29** give Cursor's browser as over 1 million and ~3 million lines respectively.
- **#54 and #59** name the OpenAI benchmark as ExploitGym and ExploitBench respectively.
- External facts here come from your issues. I did not re-check the original articles.
