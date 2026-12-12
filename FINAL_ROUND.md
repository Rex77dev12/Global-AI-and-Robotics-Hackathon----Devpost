# Final round prep: LANTERN

Only needed if the team reaches the final. Format: 5-minute talk, then 3 to 5 minutes of
questions, at least two members on camera. Judges can ask any member about any part, so every
member should be able to give the answers below in their own words.

## 5-minute talk

| Time | Part | Say |
|---|---|---|
| 0:00-0:40 | The trap | "The obvious answer is: detect everyone, match against the child, alert on the best match. With our estimates, one match is right about 6 times in 10,000. Responders would drown." |
| 0:40-1:30 | The reframe | "So we treat it as a search, like the Air France 447 search: a probability map of where the child could be, updated by every look, including the looks that found nothing." Show Fig. 2: 41 km² on foot vs 2,800 km² by car after one hour. |
| 1:30-3:00 | How it works | Fig. 1. Five stages: authorised case; anchor the time (don't trust clocks); probability map with hypotheses; evidence (matches *and* "checked, not seen"; unknown is not absent); planner (expected gain per minute, preserve footage before it is overwritten). |
| 3:00-3:45 | Safety and misuse | People decide everything. Video stays with owners. Case-bound, auto-expiring, audited. Custody check before following any adult. |
| 3:45-4:30 | What we tested and how we'd prove the rest | Our simulation on a made-up city: 66% found vs 43% for asking everyone, and 66% vs 29% for nearest-first with one reviewer; two predictions not supported, said openly. Then component tests by condition (day, IR night, clothing change) and hypotheses H1-H6 that could prove us wrong. |
| 4:30-5:00 | Close | "LANTERN doesn't promise to recognise the child. It makes sure every minute and every camera is spent where the child most likely is." |

## Likely questions (answer in under 30 seconds)

| Question | Answer |
|---|---|
| Why not just use face recognition? | Faces need about 250 px/m (IEC 62676-4); a 1080p wide camera gets that only within about 4 m. NIST also found higher false positives for children. So faces are a bonus cue, never the only evidence. |
| What is "negative evidence"? | If a camera's footage was fully checked and the child wasn't seen, the chance the child was in that camera's area goes down, and goes up elsewhere. Eq. (5). |
| And if footage is missing? | No update at all. Unknown is not absent. Treating missing footage as "not seen" would push teams away from where the child may be. |
| How do you know the time of the first frame? | We don't trust the stamp. We combine it with the camera's clock uncertainty, infrared mode, shadows/sun position, and events seen by two cameras (Eq. 1). A frame stamped 08:00 in IR with street lights on is probably 20:00. |
| What if the child changes clothes? | Long gaps use clothing-independent cues: height, build, gait, shoes, bags, companion. We say openly this is still hard. |
| Night time? | Many cameras switch to grayscale IR. Colour cues are switched off and IR-calibrated matching is used; we expect a gap to remain and say so (H4). |
| How many cameras can you handle? | Edge agents at owners send only crops: about 0.33 Mbit/s for 2,000 cameras instead of 8,000 Mbit/s of raw video. Review load is capped to the team's size. |
| Where do your numbers come from? | Every input is either cited or marked as an estimate in Table III, and a script recomputes Section V-A to V-F. Section V-G comes from our own simulation on a made-up city; we have no real-world measurements and don't claim any. |
| Did the simulation prove your design? | Partly. It supports the planner, the review queue and preservation requests. It did not show that negative evidence or the missing-footage rule matter, and we say so in Section V-G. Our guess why: each camera covers a tiny part of the map. |
| Isn't the simulation rigged in your favour? | In one way yes, and we say it: the map uses the same movement model that made the true path, which flatters LANTERN. The baselines get the same cameras, reviewers and luck. |
| Isn't this a surveillance tool? | It's locked to an authorised case with scope and expiry, has no standing face database, deletes case data at closure, needs a second approver to follow any adult, logs everything for independent review, and includes a custody check. |
| How would you get child data to test? | Consented, ethics-approved staged recordings, access-controlled, never published as raw video, deleted on a fixed date. Until then child-specific numbers are estimates. |
| Biggest weakness? | It depends on camera owners joining before an emergency. Without that, it falls back to slower clip exports. |
| What did you use AI for? | As a helper for drafting, calculations, checking references and typesetting; disclosed in the report. (Team: answer this truthfully for what you actually did.) |
