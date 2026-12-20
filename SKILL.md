---
name: skill-workflow-merger
description: Audit an existing agent-skill library and merge related skills into workflow hubs with closed loops. Use when the user has installed many skills, asks to review/dedupe/merge skills, install a new skill that overlaps existing ones, clean up skill islands, or turn scattered skills into one workflow. 审查现有 Skill、合并相关 Skill、把孤岛技能串成工作流闭环时使用。
---

# Skill Workflow Merger — 审查并合并相关 Skill

> 装 100 个孤岛，不如养 10 个闭环。
> Installing 100 isolated skills is worse than maintaining 10 closed-loop workflows.

Your job is not to collect skills. Your job is to keep the skill library
small, triggerable, and wired into workflows that verify their own output.

## Hard rules

1. **No new islands.** Before installing any new skill/tool, search the
   existing library for a related hub skill. If one exists, merge the new
   capability into it instead of creating a standalone skill.
2. **Every merge forms a closed loop:**
   `entry trigger → stepwise workflow → QC/verification → rework loop → delivery gate`.
   A merged skill without a QC step and a rework path is just a longer prompt.
3. **Resolve conflicts yourself, report the rulings.** When merged skills
   disagree, pick the rule that fits the user's stated preferences as the
   main flow, fold the other skill's good details in, and list each ruling
   in the merge report. Never leave two contradictory instructions active.
4. **Preserve provenance.** Keep original texts in the hub's `references/`,
   keep LICENSE files and source links, and note the upstream commit/version.
5. **Audit before executing.** Read any scripts a skill ships before running
   them. Note API keys, paid calls, network egress, and destructive actions.
   Never run install scripts from a post/repo blind.
6. **No secrets in skills or reports.** Flag "needs API key / paid" as a
   boolean only. Never copy tokens, cookies, or credentials into a skill,
   a merge report, or a public repo.
7. **Deletion needs a backup and a trigger test.** Before removing a merged
   island directory, confirm its full text lives in the hub, then verify the
   hub is still discoverable by the new trigger words.
8. **User hard rules outrank skill defaults.** Preferences the user stated
   (approval gates, quotas, style, cost rules) always win over any merged
   skill's built-in workflow.

## Workflow

### 1. Inventory（盘点）

Scan the skill library and list every skill: name, description, size,
scripts/references, last modified, source, license, key/paid flags.

```bash
python3 scripts/audit_skills.py ~/workspace/custom-skills --md audit.md --json audit.json
```

Adapt the path to the runtime (`~/.claude/skills`, `~/.codex/skills`,
`~/workspace/custom-skills`, …). The script is read-only and stdlib-only.

### 2. Cluster（聚类）

Group skills by domain and by overlapping triggers, not by name similarity:

- Same job, different tools (e.g. three web scrapers) → merge candidates.
- Adjacent steps of one job (design data + design critique + palette preview)
  → one workflow hub.
- Same trigger words competing for the same request → conflict, must resolve.
- Truly unrelated skills stay separate. Merging everything into one mega-skill
  is as bad as islands: it bloats context and blurs triggers.

Score each cluster: overlap, trigger conflict, maintenance cost, usage.
Recommend: merge / keep / archive / delete — with reasons, never bare labels.

### 3. Pick the hub（选总部）

The hub is the skill with the broadest correct trigger, the most complete
workflow, or the one the user already invokes by name. Everything else
becomes a route, a stage, or a reference inside the hub:

- New capability = a **route** when it is an alternative path
  (e.g. "route D: real-footage rough cut").
- New capability = a **stage** when it slots into the existing pipeline
  (e.g. "step 4: anti-template review").
- Long detail = `references/<name>.md`, loaded on demand, not inlined.

### 4. Merge（合并）

1. Move the island's full text to `hub/references/<name>.md`
   (strip its frontmatter, add a provenance header: source, version, license,
   date merged, where it now lives in the workflow).
2. Copy its LICENSE next to the hub's own license with a distinct name.
3. Rewrite the hub's `description` so the island's trigger words now hit
   the hub. Add both the user's language and English keywords if the
   runtime's skill search is keyword-based.
4. Wire the closed loop explicitly in the hub body: entry, steps, QC,
   rework path, delivery gate. Name which step the new capability owns.
5. Resolve every conflict/duplication and record the rulings.
6. Delete the island directory only after steps 1–5 verify.

### 5. Verify（验货）

- Skill search / trigger test with the island's old keywords → hub must hit.
- Run the merged capability once end-to-end on a small real or synthetic
  input; report the measured result, not "should work".
- Check no dangling references to the deleted island remain
  (`grep -r` the old path/name across the library and memory files).
- Confirm licenses and provenance survived the merge.

### 6. Report（汇报合并地图）

Always deliver a merge map, never just "done":

```text
<island> → merged into <hub> as <route/stage/reference>
Closed loop now: entry → … → QC → rework → delivery
Conflicts ruled: <each ruling in one line>
Verified: trigger hit / end-to-end test result
Removed: <island dir> (full text kept in hub/references/)
```

## Installing a new skill (the common case)

1. Evaluate first: real repo? license? maintenance? keys/paid? overlap with
   what is already installed? A skill that duplicates an existing capability
   is not installed, however many stars it has.
2. If it passes and a hub exists → merge per above, without being asked.
3. If no hub exists → install standalone, but design it as a future hub:
   clear trigger, closed loop, references split from day one.
4. Report the merge map and the test result in the same message.

## Anti-patterns

- Collecting skills like stamps; measuring the library by count.
- Merging by folder name instead of by job and trigger.
- Inlining every merged text into one giant SKILL.md (context bloat).
- Deleting islands before the hub trigger test passes.
- Leaving "see also" cross-references instead of an actual workflow step.
- Merging unrelated domains to look tidy.
- Reporting a merge as done without an end-to-end test.
