# Merge playbook — worked patterns

## Pattern A: new capability as a stage

The island improves one step of an existing pipeline.

- Example: `frontend-design` (anti-template aesthetic critique) into a
  UI/UX hub whose loop was: brief → design-system data → palette preview
  → build → screenshot QC. It became step 4, "anti-template review",
  between palette selection and building; QC failures loop back to it.
- Hub description gains the island's triggers ("frontend design",
  "anti-template", "distinctive visual direction").
- Island full text → `hub/references/frontend-design.md`, license kept
  as `hub/LICENSE-frontend-design.txt`.

## Pattern B: new capability as a route

The island is an alternative path through the same job.

- Example: `auto-editor` (silence/motion rough cut) into a
  video-production hub with routes A replica / B original / C presenter
  swap. It became route D, real-footage rough cut:
  rough cut → transcription/subtitles → assembly or editor export →
  frame/audio QC, rework by adjusting threshold/margin.
- The binary stays where it was installed; only the skill text merges.
  The hub records the binary path and version.

## Pattern C: several peers into one hub

No single dominant skill; create or promote a hub and demote peers.

- Example: four video skills (replica, virtual-crew planning, animated
  short film, presenter replacement) merged into one studio skill:
  shared hard rules at the entry, three routes, stage files under
  `references/stages/`, originals preserved under `references/`.
- Conflict rulings recorded: one storyboard table instead of four,
  one character sheet format, two voiceover modes (original narration
  vs line-aligned replica), three-frame QC as default with full-frame
  checks only where residue risk exists.

## Conflict ruling heuristics

1. User's stated hard rules > hub defaults > island defaults.
2. The stricter QC gate wins; the looser one becomes an explicit
   fast-track option, not a silent bypass.
3. One canonical artifact format per job (one storyboard table, one
   design-token format); converters live in references.
4. Cost/quota rules merge by taking the most conservative cap.
5. Language: hub body in the user's language; keep originals untranslated
   in references if translation risks losing detail, with a summary.

## Trigger-word checklist after merging

- [ ] Island's name still appears in hub description or body
- [ ] Island's top 3 trigger phrases hit the hub in skill search
- [ ] User's language + English keywords both present if search is lexical
- [ ] No other skill still claims the same trigger with different rules
- [ ] Memory/notes pointing at the island path updated to the hub
