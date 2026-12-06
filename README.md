<a href="https://ezshrimps.com"><img src="assets/header.svg" width="100%" alt="Izzy Xia · Curiosity-driven. Shipping small AI tools people actually use."></a>

<b>I build AI venture data tools at SVTR, and small tools for my own life after hours: learning Japanese, cracking stuck problems, building myself a little town. Every project below grew out of that.</b>

<a href="https://github.com/ezshrimps?tab=repositories"><img src="https://img.shields.io/github/stars/ezshrimps?style=for-the-badge&logo=github&label=stars&color=FFA657" alt="total stars"></a> <a href="https://github.com/ezshrimps?tab=followers"><img src="https://img.shields.io/github/followers/ezshrimps?style=for-the-badge&logo=github&label=followers&color=39D3BB" alt="followers"></a> <a href="https://ezshrimps.com"><img src="https://img.shields.io/badge/ezshrimps.com-0d1117?style=for-the-badge&logo=googlechrome&logoColor=white" alt="ezshrimps.com"></a> <a href="https://svtr.ai"><img src="https://img.shields.io/badge/work-svtr.ai-0d1117?style=for-the-badge&logo=databricks&logoColor=FFA657" alt="svtr.ai"></a>

<img src="assets/divider-skills.svg" width="100%" alt="">

## 🧰 Claude Code skills

<b>Things I kept doing by hand, turned into open-source Claude Code skills. Drop one into <code>&#126;/.claude/skills/</code> and it works.</b>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/ezshrimps/personal-dashboard-skill"><img src="assets/card-dashboard.svg" width="100%" alt="personal-dashboard-skill: a short chat in, your own daily dashboard out."></a><br>
🗂️ <b><a href="https://github.com/ezshrimps/personal-dashboard-skill">personal-dashboard-skill</a></b><br>
A short chat in, your own daily dashboard out.<br>
<a href="https://github.com/ezshrimps/personal-dashboard-skill"><img src="https://img.shields.io/github/stars/ezshrimps/personal-dashboard-skill?style=flat-square&logo=github&label=stars&color=58A6FF" alt="personal-dashboard-skill stars"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/ezshrimps/golf-course-vlog-skill"><img src="assets/card-golf.svg" width="100%" alt="golf-course-vlog-skill: raw round footage in, a full-course vlog out."></a><br>
⛳ <b><a href="https://github.com/ezshrimps/golf-course-vlog-skill">golf-course-vlog-skill</a></b><br>
Raw round footage in, a full-course vlog out.<br>
<a href="https://github.com/ezshrimps/golf-course-vlog-skill"><img src="https://img.shields.io/github/stars/ezshrimps/golf-course-vlog-skill?style=flat-square&logo=github&label=stars&color=7EE787" alt="golf-course-vlog-skill stars"></a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/ezshrimps/bp-parser-skill"><img src="assets/card-bpskill.svg" width="100%" alt="bp-parser-skill: pitch deck in, an evidence-backed research report out."></a><br>
🔍 <b><a href="https://github.com/ezshrimps/bp-parser-skill">bp-parser-skill</a></b><br>
Pitch deck in, an evidence-backed research report out.<br>
<a href="https://github.com/ezshrimps/bp-parser-skill"><img src="https://img.shields.io/github/stars/ezshrimps/bp-parser-skill?style=flat-square&logo=github&label=stars&color=F78166" alt="bp-parser-skill stars"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/ezshrimps/claude-usage-skill"><img src="assets/card-claude-usage.svg" width="100%" alt="claude-usage-skill: my daily Claude Code tokens as a heatmap."></a><br>
🔥 <b><a href="https://github.com/ezshrimps/claude-usage-skill">claude-usage-skill</a></b><br>
My Claude Code tokens, one square per day (this heatmap updates daily).<br>
<a href="https://github.com/ezshrimps/claude-usage-skill"><img src="https://img.shields.io/github/stars/ezshrimps/claude-usage-skill?style=flat-square&logo=github&label=stars&color=FFA657" alt="claude-usage-skill stars"></a>
</td>
</tr>
</table>

<details>
<summary><b>What each one does</b></summary>

### 🗂️ [personal-dashboard-skill](https://github.com/ezshrimps/personal-dashboard-skill)

<b>A short chat in, your own daily dashboard out.</b> Friends wanted a dashboard like mine, but everyone tracks different things. So I split mine into blocks you can switch on and off and turned it into a Claude Code skill. It asks whether you're a student, working, job hunting, freelancing or setting this up for a parent, recommends a preset, and lets you pick what the home page shows. Anything the presets miss, like water, piano practice, medication or mood, becomes a custom tracker through a few questions, with no code. One-sentence entry, bank alerts or a pasted statement for spending, and a morning brief are built in. The UI is in Chinese or English, with currency and dates for your region.

### ⛳ [golf-course-vlog-skill](https://github.com/ezshrimps/golf-course-vlog-skill)

<b>Raw round footage in, a full-course vlog out.</b> After a round with 70+ clips, I turned the whole edit into a Claude Code skill. YOLO pose plus impact-sound detection finds every shot, and OpenStreetMap draws each hole. On top goes a broadcast-style overlay: a hole HUD, swing tracer, ball tracking, and cards with ball speed, carry and tempo. It can also cut a best-shots reel, or sync every impact to the kick drum of a song.

### 🔍 [bp-parser-skill](https://github.com/ezshrimps/bp-parser-skill)

<b>Pitch deck in, an evidence-backed research report out.</b> The slow part of reading a deck is checking it. This Claude Code skill pulls out the 8 to 15 claims the case rests on, checks each against the company site, press, funding records, founder history and registries, and labels it verified, conflicting or unconfirmed, never calling missing evidence false. It then scores team, market, product, traction and moat with an evidence level on every score, and adds competitors and DD questions anchored to the deck.

### 🔥 [claude-usage-skill](https://github.com/ezshrimps/claude-usage-skill)

<b>How much I build with Claude Code, one square per day.</b> A scheduled task on my machine reads my local Claude Code session logs every day, counts tokens only (never the conversations), keeps the history in this repo and redraws the heatmap above. The stats script, a 30-day usage dashboard and this card are packaged as [claude-usage-skill](https://github.com/ezshrimps/claude-usage-skill).

```bash
git clone https://github.com/ezshrimps/<skill-repo> ~/.claude/skills/<name>
```

</details>

<img src="assets/divider-funding.svg" width="100%" alt="">

## 📡 funding.log

<a href="https://svtr.ai/stream?lang=en"><img src="assets/card-funding.svg" width="100%" alt="funding.log: the biggest AI rounds, delivered every morning."></a>

<b>The week's biggest AI rounds, delivered every morning.</b> This block reads straight from the SVTR AI Venture Database I work on: a daily GitHub Action pulls the five biggest AI rounds of the past 7 days through svtr.ai's MCP server and refreshes the table below.

<!-- FUNDING:START -->
| Date | Company | Sector | Round | Amount | Lead |
|---|---|---|---|---:|---|
| 12-03 | **Cognition** | Developer Tools | Undisclosed | $3B | Founders Fund + |
| 12-03 | **Baseten** | Training & Inference | Series D+ | $3B | Altimeter Capital + |
| 12-03 | **Aikido Security** | Security | Series C | $370M | PSG Equity |
| 12-03 | **Panthalassa** | Compute | — | $250M | Resilience Reserve + |
| 12-03 | **Antidote Health** | Fintech | Equity + Debt | $200M | Flint Capital |
<!-- FUNDING:END -->

<sub>→ full stream at [svtr.ai/stream](https://svtr.ai/stream?lang=en)</sub>

<img src="assets/divider-lyrics.svg" width="100%" alt="">

## 🎌 Japanese Lyrics Parser

<a href="https://japanese-songs-lyrics-parser.vercel.app"><img src="assets/card-lyrics.svg" width="100%" alt="Lyrics Parser: every lyric is a Japanese lesson."></a>

<b>Every lyric is a Japanese lesson.</b> Paste a whole song: every kanji gets its furigana, every line gets romaji and a translation, and the grammar is broken down word by word. Inspired by a Bilibili creator. There's a web app and a WeChat mini-program.

<a href="https://japanese-songs-lyrics-parser.vercel.app"><img src="https://img.shields.io/badge/▶_Try_it-live-1f9e8c?style=for-the-badge" alt="Try it"></a>
<a href="https://github.com/ezshrimps/Japanese-Songs-Lyrics-Parser"><img src="https://img.shields.io/github/stars/ezshrimps/Japanese-Songs-Lyrics-Parser?style=for-the-badge&logo=github&label=web&color=39D3BB" alt="web on GitHub"></a>
<a href="https://github.com/ezshrimps/ShrimpLyricsParser"><img src="https://img.shields.io/github/stars/ezshrimps/ShrimpLyricsParser?style=for-the-badge&logo=wechat&logoColor=white&label=mini--program&color=39D3BB" alt="mini-program on GitHub"></a>
<a href="https://github.com/ezshrimps/ShrimpWxBackend"><img src="https://img.shields.io/github/stars/ezshrimps/ShrimpWxBackend?style=for-the-badge&logo=nextdotjs&label=backend&color=39D3BB" alt="backend on GitHub"></a>

<img src="assets/divider-triz.svg" width="100%" alt="">

## 💡 ShrimpTRIZ

<a href="https://shrimp-triz.vercel.app"><img src="assets/card-triz.svg" width="100%" alt="ShrimpTRIZ: stuck? Let 40 inventive principles have a go."></a>

<b>Stuck? Let 40 inventive principles have a go.</b> Inspired by AutoTRIZ: describe what you want to improve and what you're afraid to lose, and it untangles the contradiction underneath and picks principles worth trying.

<a href="https://shrimp-triz.vercel.app"><img src="https://img.shields.io/badge/▶_Try_it-live-b08800?style=for-the-badge" alt="Try it"></a>

<img src="assets/divider-planet.svg" width="100%" alt="">

## 🪐 personal-little-planet

<img src="assets/card-planet.svg" width="100%" alt="Little Planet: a floating town you can walk into.">

<b>A personal manual you can walk into.</b> Not a résumé page but a floating Three.js town: nine interiors to step into, holding my hobbies, collections, travel map and photography. Still under construction.

<img src="https://img.shields.io/badge/🔒_private-coming_soon-A493FF?style=for-the-badge" alt="private, coming soon">

<img src="assets/divider-end.svg" width="100%" alt="">

## 📦 More

| | Project | In one line |
|---|---|---|
| 📱 | **SVTR-MiniProgram** 🔒 | SVTR's venture database as a WeChat mini-program |
| 📒 | [**attention-is-all-i-read**](https://github.com/ezshrimps/attention-is-all-i-read) | My research log and methods |
| 🌐 | [**Personal-Website**](https://github.com/ezshrimps/Personal-Website) | [ezshrimps.com](https://ezshrimps.com): code, photography, rhythm games and pickleball |

**🤝 Contributions**: merged [PR #332](https://github.com/KoljaB/RealtimeTTS/pull/332) into [RealtimeTTS](https://github.com/KoljaB/RealtimeTTS), so the "synthesis finished" message respects the `log_synthesized_text` flag; added a visualization module on top of [iDesignGPT](https://github.com/ezshrimps/VisualiDesignGPT).

<details>
<summary><b>🕒 Recently pushed</b></summary>
<br>

<!-- ACTIVITY:START -->
- `2026-12-05` [osvcut](https://github.com/ezshrimps/osvcut)
- `2026-11-19` [vlog-edit-skill](https://github.com/ezshrimps/vlog-edit-skill)
- `2026-11-17` [claude-usage-skill](https://github.com/ezshrimps/claude-usage-skill)
- `2026-11-12` [embervow](https://github.com/ezshrimps/embervow)
- `2026-11-09` [izzy-daily](https://github.com/ezshrimps/izzy-daily)
<!-- ACTIVITY:END -->

</details>

<img src="assets/divider-end.svg" width="100%" alt="">

<a href="https://ezshrimps.com"><img src="assets/footer.svg" width="100%" alt="If something here makes you smile, a star means a lot. ezshrimps.com · svtr.ai"></a>

<p align="center">
<!-- UPDATED:START -->
<sub>last sync: 2026-12-06 22:06 UTC</sub>
<!-- UPDATED:END -->
</p>
