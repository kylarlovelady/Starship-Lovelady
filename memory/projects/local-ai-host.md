# Local AI host (owners: Tinker for hardware, Echo for software; Kylar voice 2026-12-20, filed by Captain)
Goal (Kylar): host a strong, fast model at home that he controls and that never changes under him: the main brain for Home Assistant, Jarvis answers and Kalshi analysis. Cloud AI stays as a helper for live data and hard questions. He leans to open Chinese models (Qwen from Alibaba, DeepSeek) and asked about Chinese GPU cards.
Boundary: the Captain helps with hosting, picking and tuning models, and building the assistant around them. The Captain does not help hunt for ways around any model's safety rules.

## Facts (labels matter)
- Magnitude (open source engine that spreads sparse mixture-of-experts models across GPU, RAM and SSD): VERIFIED on its GitHub page, 12-20. See ideas.md.
- Desktop (loveladypc): RTX 2060 per hardware-inventory; VRAM size and RAM NOT CONFIRMED (Kylar will check at home).
- From the voice call (ranking sites read by the voice assistant, NOT CONFIRMED by the Captain): top raw power DeepSeek V4 and Kimi K3 (server-class); single-card pick Qwen 3.8 at 27B (about 20 GB at 32B size); GLM and a Qwen coder model also listed. DeepSeek: stronger on math and step-by-step reasoning. Qwen: stronger on coding and everyday chat, good tool use. A "Qwen4 35B" was said to be released Dec 4: NOT CONFIRMED.
- Rough cost tiers said on the call, all EST and NOT CONFIRMED: one used 24 GB card box about $2k; 48 GB or two cards $4k to $8k; top end tens of thousands or more. Budget ceiling: Kylar does not know yet.
- Qwen app: official download page lists App Store and Google Play, but sources disagree on the US App Store; chat.qwen.ai works in a browser. Cloud app = chats go to Alibaba, not private.

## To do (owner)
1. Step one, free (Echo): when Kylar is home, install Ollama on the desktop, pull a mid-size Qwen, test on the 2060 and see how it feels. Needs RAM and VRAM numbers from Kylar.
2. Price builds at 4 tiers with real prices, VERIFIED or EST (Tinker): used 24 GB card box, 48 GB or 2 cards, budget multi-GPU rig (old cards, 12 GB each), and the top end. Include a clear pick.
3. Chinese GPU cards (Tinker): which are sold in the US, price, software support for Qwen and DeepSeek, owner reports. Give a clear call vs a used NVIDIA card.
4. Exact model sizes and memory needs for the shortlist (Echo).
5. Check whether Magnitude helps on the 2060 desktop (Echo).

## Model council (owner Tinker, idea): "deep research" keyword fans one question out to about 10 models and the Captain compares answers and disagreements. Free chat sites cannot be used by a program; use pay-per-use through one router service with one key (NOT CONFIRMED which service or prices). Monthly cap tracked by Penny against the $100 budget. Keep personal questions out of council prompts. Keys live on the Pi only, never in the repo. Tinker prices router options and cost per question.

## Kylar's vision answers (voice interview 2026-12-20 23:18, filed by Captain)
Kylar calls the whole thing the home lab. Main goal: the most helpful AI agent for his family, everything connected, running at home.
- Reliability first: alarms, timers and Hue lights work every single time (about 100%).
- Truth: answers must be factual, not softened or censored (he says American and Chinese models both do it). Captain's honest note: no model is a perfect truth machine, local ones also make things up; the fix is checking against real sources and showing them (model council). Kept in plan.
- Self-healing and hardened: it notices problems and fixes them. He wants control and deep customization.
- Learning from corrections: a correction applies ONCE right then. Jarvis then asks "want me to do it that way from now on?" and only a yes makes it a permanent habit. Jarvis keeps a list of what it has learned that Kylar can view and delete from. (Owner: Echo, TO BUILD.)
- Cameras that know who people are: recognize EVERYONE (family, friends, regular visitors) and flag unknown faces. At the door, an unknown person gets BOTH a spoken announcement and a snapshot sent to his phone, ONE alert per visit. Face profiles and snapshots stay on the Pi only, never in the repo or cloud, deletable per person with one command. Tell regular visitors they are recognized. Cameras still ON HOLD (research first). Owner: Tinker for hardware, Echo for software.
- Everything local: learning and memory live on the Pi at home. Phone reaches the Pi through Tailscale (private tunnel).
- Move off GitHub to a home code server: YES (Kylar, "Yes, definitely"). See to-do 6.
- Also wants: help the family be smarter and better stewards of the earth (long-term, no plan yet).

## To do additions
6. Self-hosted Git server at home to replace public GitHub (owner Echo, with Tinker for hardware). Gitea is the free option the Captain named; NOT CONFIRMED as the best pick. Per the proven-builds rule: find 3+ dated owner reports of Gitea (and alternatives such as Forgejo) running on a Pi 5 or home server, and how agents, the Pi cron pull, Claude scheduled agents and phone access would work. Open problem: the scheduled agents and the Captain reach the repo through GitHub from the cloud, so a home-only server needs a safe way in (Tailscale) or a mirror; this must be solved before moving. Do not move anything until Kylar approves the plan. Until then GitHub stays, and no secrets go in it.
7. Corrections-to-habits flow with confirm and viewable learned list (Echo).
8. Face recognition plan with the privacy rules above (Tinker research, Echo build), after cameras are un-held.

## More vision answers (voice 2026-12-20 23:25-23:42, filed by Captain)
- Location: big entertainment center with a cabinet; plan is to grow the home lab into it, cut large square vents in the back and add fans. Cabinet size NOT CONFIRMED (Captain asked, no answer yet). Planning notes (general practice, not yet checked against owner builds): airflow path cool in low and hot out high, dust filters on intake, temperature sensor feeding Home Assistant with an alert, surge protector sized for a GPU box plus router and drives. Tinker to verify with 3+ owner builds of cabinet-housed servers before buying anything. A single GPU can draw a few hundred watts.
- Budget: no hard cap. Will pay a lot for a reliable, hardened, self-healing system that keeps family information safe and gives enough AI power for the businesses. Wants it built in stages, most needed first.
- Stages (Captain proposed, Kylar did not object): 1 mics, bedroom Pi, rock-solid alarms. 2 hosting box and cameras. 3 grow the box as needs get clear. Every big purchase gets the proven-build check first.
- Businesses: wants AI help with ALL of it (books, 3D printing, Kalshi, house), no first pick ("whatever needs it"). So buy for headroom: extra GPU slots, lots of RAM, fast storage; each business gets its own agent sharing the local models.
- Access: phone, work laptop and at home, all through Tailscale (no open public ports). Work-laptop Tailscale needs a test; notes say it connected on work Wi-Fi earlier (NOT re-verified).
- ANSWERED 12-20 23:56: ONE place for everything. The Starship is home base with the cockpit, Jarvis and each agent's office inside it. Keep a home-screen shortcut straight to the cockpit (trading one tap away).

## Talk to the Captain from the Starship (Kylar voice 2026-12-20 23:56; owner Echo to build, Captain filed)
- Wants BOTH voice and a text box in the Starship, used ONLY to talk to the Captain (this chat, the "Lovelady AI assistant" chat). The Captain passes work to the right agent. Same memory whether he calls or types.
- HARD REQUIREMENT: the talk buttons must open THIS existing chat with its history. NEVER start a new session. Kylar says the Claude phone widget starts a new session every time.
- Checked 12-20: the Claude iPhone widget only offers "start a new chat" and "dictation mode" buttons (Claude help center article on iOS widgets). No chat picker found: VERIFIED that the widget cannot be pointed at one chat.
- Claude's mobile app answers to claude:// links and to https://claude.ai/code/... universal links, which can open an existing Code session (Claude help center "Open the Claude mobile app with a link"; I saw the Italian/German/Portuguese copies, the English table was cut off, so the exact session link format is NOT CONFIRMED). This chat's session link is in the commit trailers (claude.ai/code/session_...). Plan: Starship buttons are plain links to that session URL; Kylar tests once on his iPhone that it lands in this same chat. NOT CONFIRMED until he tests.
- Limit: a link only opens the chat; it cannot send his typed text into it. A Starship text box would need to pass text another way (prefill is documented only for new chats): NOT CONFIRMED, Echo to research with 3+ sources.


## Model sources (Kylar voice 2026-12-21)
- Hugging Face (huggingface.co) is a regular source for choosing and checking models for the home lab: model cards, leaderboards, community discussions. Standing rule is in CLAUDE.md. Which model for hard answers is still undecided; Echo to compare candidates on Hugging Face plus 2 other independent sources.
