<p align="center"><img src=".github/images/logo.png" alt="Sign Guys NYC logo" width="160"></p>

# signhanger

A Claude skill for New York City sign work. It answers from the rules, names the code section, and marks what still needs checking.

**Covers**

- Construction site signs: DOB fence and sidewalk shed panels, FDNY site signs
- Signs required in buildings: FDNY, DOB and HPD
- Business signs: zoning size limits, permits, who can file, Building Code Appendix H
- Special and Master Sign Hanger licenses: who can hang what, supervision, applying, exam prep
- Master Sign Hanger responsibilities: job checklists, supervision, danger signs, accidents, and what is in or out of scope
- A section-by-section sign index for the 2022 Building Code and Fire Code chapters reviewed
- A small calculator for sign area, license class, plastic limits and rigging study math

Rules checked December 22, 2026. Anything marked **VERIFY** was not confirmed against the full code text.

## Install in the Claude app

1. Download [`signhanger.skill`](https://github.com/signguysnyc/nycsignhanger/raw/main/signhanger.skill).
2. In Claude, open the skills area in settings or customization and upload the file. Menu names vary by app version, and your organization has to allow uploaded skills.
3. Start a new chat and type `/signhanger` followed by your question.

If you installed the older `nyc-required-signage` skill, remove it. This one replaces it.

## Install in Claude Code

```
git clone https://github.com/signguysnyc/nycsignhanger.git ~/.claude/skills/signhanger
```

## Try it

- `/signhanger What signs does a 45 ft wide new building site with a fence and sidewalk shed need?`
- `/signhanger C2 store, 30 ft of frontage, wants a lit sign. How big can it be?`
- `/signhanger 60 sq ft wall sign, 400 lb, projects 12 inches. Who can hang it and who files?`
- `/signhanger Give me 10 practice questions for the Master Sign Hanger exam.`

## Disclaimer

General reference, not legal, engineering or safety advice. Not affiliated with or endorsed by the City of New York. Confirm requirements with the current code, the agency or a registered design professional. A qualified person must plan every lift.

## Checks

`python3 -m unittest discover -s tests` tests the calculator, and GitHub runs it on every change. CodeRabbit reviews pull requests using `.coderabbit.yaml`, once it is installed on GitHub for this repo.
