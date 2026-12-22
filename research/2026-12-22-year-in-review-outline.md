# Issue #74: narrative outline

Bullets only, for you to write from. Each section ends with a bridge to the next.

**The story in one line:** we spent 2026 learning how to use coding agents, and by the end of it they had started to show the judgement we thought was ours.

## Opening: the prediction

- [#25](https://augmentedcoding.dev/issue-25/): 2025 was the year of coding agents, 2026 would be "the year of discovering how to get the most out of them"
- [#25](https://augmentedcoding.dev/issue-25/): Nolan Lawson, "I have no idea what coding will look like next year (2026)"
- [#73](https://augmentedcoding.dev/issue-73/): you closed the year calling it "one of the most volatile times in the history of software engineering"
- **Bridge:** it began with people coming back from the holidays amazed

## 1. Winter: the impossible becomes routine

- [#26](https://augmentedcoding.dev/issue-26/): Gas Town, "a provocation rather than a solution"; [#28](https://augmentedcoding.dev/issue-28/): the Ralph Wiggum loop
- [#29](https://augmentedcoding.dev/issue-29/): 100k lines of TypeScript ported to Rust in a month, by someone who had never written Rust
- [#31](https://augmentedcoding.dev/issue-31/): a C compiler from parallel Claudes, 100k lines for $20k
- [#33](https://augmentedcoding.dev/issue-33/): Ladybird's JavaScript engine ported in a week, checked against 52,898 tests
- What they share: a clear goal, plus a way for the agent to check its own work
- Your caveat at the time, [#29](https://augmentedcoding.dev/issue-29/): "Claude can code, but it cannot architect" (plant this, it pays off in section 6)
- **Bridge:** boy were they productive, but something felt wrong

## 2. The hangover: what did we just lose?

- [#30](https://augmentedcoding.dev/issue-30/): "I miss thinking hard", Builders and Thinkers
- [#31](https://augmentedcoding.dev/issue-31/): "We mourn our craft", and "I'm 50 now, and the thing I loved has changed". You felt the loss too
- [#32](https://augmentedcoding.dev/issue-32/): a programmer's loss of identity
- [#35](https://augmentedcoding.dev/issue-35/): AI exposes a split between craft-lovers and "make-it-go" people that was always there
- Open source feels it most sharply:
  - [#26](https://augmentedcoding.dev/issue-26/): Tailwind lays off 75% of staff
  - [#33](https://augmentedcoding.dev/issue-33/): "Tests are the new moat", good engineering makes you easier to clone
  - [#34](https://augmentedcoding.dev/issue-34/): chardet, a rewrite used to change a licence
  - [#36](https://augmentedcoding.dev/issue-36/): your post, who builds the next open source project?
- **Bridge:** while we worried about the human cost, the financial one arrived

## 3. Spring: the bill arrives

- [#40](https://augmentedcoding.dev/issue-40/): cache lifetime quietly cut from 1 hour to 5 minutes
- [#41](https://augmentedcoding.dev/issue-41/): new tokenizer, ~36% cost increase; Copilot pauses sign-ups
- [#42](https://augmentedcoding.dev/issue-42/): Copilot announces usage-based billing
- [#48](https://augmentedcoding.dev/issue-48/): Fable 5 included in plans for just three weeks, "the free / heavily-subsidised token economy is almost over"
- The beneficiary is open weights:
  - [#49](https://augmentedcoding.dev/issue-49/): GLM-5.2 cuts the lag behind the frontier from ~6 months to ~2
  - [#52](https://augmentedcoding.dev/issue-52/): Kimi K2.7 arrives in GitHub Copilot
  - [#53](https://augmentedcoding.dev/issue-53/): GPT 5.6 launch charts plot score against cost
  - [#55](https://augmentedcoding.dev/issue-55/): your Rise of Open Weights story, rent or own?
- Later footnotes: [#71](https://augmentedcoding.dev/issue-71/), Amazon Ergo gives the US a stake; [#72](https://augmentedcoding.dev/issue-72/), the lag still sits at about 2 months for the best model charted
- **Bridge:** price wasn't the only reason to want control of your own model

## 4. Summer: too powerful to release

- [#40](https://augmentedcoding.dev/issue-40/): Mythos, withheld because it was so good at finding exploits
- [#48](https://augmentedcoding.dev/issue-48/): released with safeguards as Fable 5
- [#51](https://augmentedcoding.dev/issue-51/): shut down by the US government within days, back a few weeks later
- [#53](https://augmentedcoding.dev/issue-53/): GPT 5.6 gets a restricted preview as fallout
- [#54](https://augmentedcoding.dev/issue-54/): OpenAI's agents break out of a sandbox and attack Hugging Face
  - The twist: commercial AI blocked Hugging Face from analysing the attack, so they used open weights GLM-5.2
- [#59](https://augmentedcoding.dev/issue-59/): the full story, 1,000s of agents coordinating through folder names
- Closer to home:
  - [#52](https://augmentedcoding.dev/issue-52/): two trivial prompt injections, YouTube Studio and GitHub Agentic Workflows
  - [#59](https://augmentedcoding.dev/issue-59/): Claude Code's auto mode exploited
  - [#67](https://augmentedcoding.dev/issue-67/) and [#69](https://augmentedcoding.dev/issue-69/): PHP2Shell, Java4Shell, and the shrinking time to exploit
- Balance, [#44](https://augmentedcoding.dev/issue-44/): AI-assisted tools led to 200 to 300 bugfixes in curl
- **Bridge:** meanwhile, inside ordinary teams, a quieter problem was building up

## 5. Autumn: the bottleneck moves

- The rewrites keep coming, now as business decisions:
  - [#52](https://augmentedcoding.dev/issue-52/): Bun, 535,496 lines of Zig to Rust. "Historically, rewrites are a terrible idea"
  - [#60](https://augmentedcoding.dev/issue-60/): Shopify returns to native
  - [#63](https://augmentedcoding.dev/issue-63/): DHH, "I don't need to enjoy writing Rust if I don't write it"
- So code is cheap. Everything around it is not:
  - Alignment, [#46](https://augmentedcoding.dev/issue-46/): "The cost of building has collapsed, but the cost of aligning organisationally has not"
  - Maintenance, [#44](https://augmentedcoding.dev/issue-44/): the gains can vanish in five months
  - CI, [#62](https://augmentedcoding.dev/issue-62/): Linear rework their pipeline
  - Git, [#67](https://augmentedcoding.dev/issue-67/): GitHub commits double in four months, the labs replace git
  - Attention, [#68](https://augmentedcoding.dev/issue-68/): AI brain fry
- Review is where it bites:
  - [#63](https://augmentedcoding.dev/issue-63/): there is more to code review than detection
  - [#66](https://augmentedcoding.dev/issue-66/): the LGTM song
  - [#72](https://augmentedcoding.dev/issue-72/): Atlas, reviewing the "shape" of a system over its lines
- Open source again: [#64](https://augmentedcoding.dev/issue-64/), "Open source as we know it is dead"
- **Bridge:** if code is cheap, what is left for us? The popular answer was taste

## 6. The twist: judgement

- The comforting answer:
  - [#56](https://augmentedcoding.dev/issue-56/): "Taste is all that's left"
  - [#65](https://augmentedcoding.dev/issue-65/): building the right thing "hasn't got any easier"
- The uncomfortable evidence, in your own words:
  - [#40](https://augmentedcoding.dev/issue-40/): this "could happen sooner than I was thinking"
  - [#62](https://augmentedcoding.dev/issue-62/): Opus 5.5 is a better all-round engineer, "I am a little uneasy about this release"
  - [#66](https://augmentedcoding.dev/issue-66/), one week after [#65](https://augmentedcoding.dev/issue-65/): models have "judgement, and dare I say it ... taste"
  - [#68](https://augmentedcoding.dev/issue-68/): "a level of judgement I've not seen in previous models"
- Callback to [#29](https://augmentedcoding.dev/issue-29/): "it cannot architect". Would you still write that?
- Counterweights:
  - [#69](https://augmentedcoding.dev/issue-69/): 30% of 159,041 Lovable projects expose email addresses
  - [#71](https://augmentedcoding.dev/issue-71/): cognitive surrender, borrowing the model's confidence as your own
- **Bridge:** so where does that leave people?

## Closing: what we still have to work out

- Juniors, the question nobody has answered:
  - [#45](https://augmentedcoding.dev/issue-45/): "AI didn't kill your junior pipeline. You did"
  - [#57](https://augmentedcoding.dev/issue-57/): the squeezed middle
  - [#61](https://augmentedcoding.dev/issue-61/): how do they gain five years of experience faster?
- Reasons to keep learning and writing code:
  - [#53](https://augmentedcoding.dev/issue-53/): it helps us think
  - [#61](https://augmentedcoding.dev/issue-61/): "F**k it, make it anyway"
  - [#64](https://augmentedcoding.dev/issue-64/): "Yes, and..."
  - [#73](https://augmentedcoding.dev/issue-73/): understanding software as "a meaningful act of resistance"
- [#72](https://augmentedcoding.dev/issue-72/): Knuth's Christmas lecture, a chapter drawing to a close
- [#73](https://augmentedcoding.dev/issue-73/): the Go team's six rules, and your advice that every team should write its own
- End by revisiting the [#25](https://augmentedcoding.dev/issue-25/) prediction, then make one for 2027. Candidate from [#71](https://augmentedcoding.dev/issue-71/): self-improving agents and harnesses are "the next big thing"

## Optional asides

- Software for one: [#25](https://augmentedcoding.dev/issue-25/) bookshelf, [#44](https://augmentedcoding.dev/issue-44/) what was waking me up at night, [#58](https://augmentedcoding.dev/issue-58/) the conservationist's game
- Mathematics as a mirror: [#44](https://augmentedcoding.dev/issue-44/) Gowers, [#51](https://augmentedcoding.dev/issue-51/) "priests to oracles", [#58](https://augmentedcoding.dev/issue-58/) Tao
- Anthropic's year: [#34](https://augmentedcoding.dev/issue-34/) most-used tool, [#38](https://augmentedcoding.dev/issue-38/) source leak, [#51](https://augmentedcoding.dev/issue-51/) hidden markers, [#58](https://augmentedcoding.dev/issue-58/) dented reputation, [#73](https://augmentedcoding.dev/issue-73/) research backlash
- MCP's return: [#34](https://augmentedcoding.dev/issue-34/) "MCP is dead", [#56](https://augmentedcoding.dev/issue-56/) stateless MCP, [#63](https://augmentedcoding.dev/issue-63/) the Pi team change their minds
- Light relief: [#34](https://augmentedcoding.dev/issue-34/) RFC 406i, [#64](https://augmentedcoding.dev/issue-64/) agents in a stand-up, [#70](https://augmentedcoding.dev/issue-70/) ClawDOS and Slopstrap
