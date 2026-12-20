# Skill Workflow Merger

**装 100 个孤岛，不如养 10 个闭环。**
*Installing 100 isolated skills is worse than maintaining 10 closed-loop workflows.*

An agent skill that audits your existing skill library and merges related
skills into workflow hubs — instead of letting every new install become
another island your agent forgets to use.

## The problem

You install skills from posts and repos. Each one lands as its own folder.
A month later:

- the agent doesn't remember to trigger half of them,
- several skills compete for the same request with contradictory rules,
- overlapping tools (three scrapers, two design skills) bloat context,
- and none of them verify their own output.

The fix is not more skills. It is **management**: cluster by job, pick a
hub, merge the rest in as routes/stages/references, and wire every hub
into a closed loop — entry trigger → stepwise workflow → QC → rework
loop → delivery gate.

## What this skill does

1. **Inventory** — read-only scan of your skill library
   (`scripts/audit_skills.py`, stdlib-only): name, description, size,
   scripts/references, API-key/paid flags, plus merge-candidate pairs by
   description overlap.
2. **Cluster** — group by domain, job, and trigger conflict; recommend
   merge / keep / archive / delete with reasons.
3. **Pick the hub** — broadest correct trigger wins; everything else
   becomes a route, a stage, or an on-demand reference inside it.
4. **Merge** — full text and licenses preserved in `hub/references/`,
   hub description rewritten so old trigger words hit the hub,
   conflicts ruled on and recorded, island directory deleted only after
   verification.
5. **Verify** — trigger test with the island's old keywords, one
   end-to-end run of the merged capability, dangling-reference grep.
6. **Report** — a merge map every time: what merged where, the closed
   loop now, conflict rulings, test result.

It also governs **new installs**: evaluate overlap first; if a hub
exists, merge into it without being asked; if a skill duplicates an
existing capability, don't install it however many stars it has.

## Install

Copy `SKILL.md` (and `scripts/`) into your agent's skills directory, e.g.:

```bash
git clone https://github.com/skyblueman613-crypto/skill-workflow-merger.git
cp -r skill-workflow-merger ~/.claude/skills/        # Claude Code
cp -r skill-workflow-merger ~/workspace/custom-skills/ # Muse / other runtimes
```

Then tell your agent: *"审查我现有的 skill，把相关的合并成工作流闭环"*
or *"audit my skills and merge the related ones into workflow hubs"*.

## Audit script

```bash
python3 scripts/audit_skills.py ~/workspace/custom-skills --md audit.md
```

Read-only, Python 3 stdlib only, no network. Overlap scores are hints,
not verdicts — merge by job and trigger, not keyword similarity alone.

## Real examples

- Anthropic's `frontend-design` merged into a UI/UX design hub as the
  anti-template review stage of a 6-step design loop
  (brief → design data → palette preview → anti-template review →
  build → screenshot QC with rework).
- `auto-editor` (silence removal) merged into a video-production hub as
  a real-footage route (rough cut → subtitles → assembly → frame QC).
- Four video skills (replica, virtual crew, animated short film,
  presenter replacement) merged into one hub with three routes and
  shared hard rules.

See `examples/merge-map.example.md` for the report format.

## License

MIT
