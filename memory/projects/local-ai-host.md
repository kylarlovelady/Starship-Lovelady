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
