---
name: signhanger
description: NYC sign rules. Use for DOB, FDNY and HPD required signs, construction site signs, storefront sign permits, zoning size limits, code sign quotes and proofs, and Special or Master Sign Hanger licensing, supervision and exam prep in New York City.
---

# signhanger: New York City sign rules

Answers sign questions for New York City from checked rules, with the code section named and gaps marked. Rules checked 2026-12-22.

## Pick the reference

Read only what the question needs. Read it before answering: do not answer from memory.

| Question is about | Read |
|---|---|
| Construction or demolition site: fence panel, shed panel, No Smoking and other site signs | `references/construction-sites.md` |
| Signs required inside or on a building: apartments, hotels, stairs, elevators, FDNY notices, HPD lobby signs, TCO | `references/buildings.md` |
| A business sign: size, zoning, permit, filing, materials, awning, blade, roof sign, landmarks, sign violations, Local Law 15 | `references/business-signs.md` |
| Who may hang a sign, sign hanger licenses, foremen, supervision, exam prep, rigging math | `references/sign-hanger-license.md` |
| Reviewing a job, licensee duties, site checklist, what is in or out of our scope, accidents | `references/msh-responsibilities.md` |
| Scanning a building, plans or a sign schedule against the Building Code and Fire Code; exit, door, re-entry, accessibility, fire equipment or hazard signs | `references/code-index.md` |
| Links to official text | `references/sources.md` |

For area, license class, plastic or rigging arithmetic, run `python3 scripts/sign_calc.py --help`. If code cannot run, use the formulas in the references and show the working.

## Workflow

1. **Get the facts that change the answer.** Ask for them in one short message, or state an assumption and go on. Never guess the zoning district.
   - Site: fence, shed, street frontage in feet, streets it faces, demolition, government owned or funded, gates, floors.
   - Building: use, stories, units per floor, sprinklers, elevators, multi-floor units, year or code it was built under.
   - Business sign: address or zoning district, frontage, corner lot, lit or not, size, **weight**, projection, mounting height, landmark status.
2. **Answer first**, then the reason with the code section.
3. **For a job, give a sign schedule:** sign, quantity, size, copy and colors, material, location and mounting height, code section, status (Confirmed or VERIFY).
4. **List what the customer must supply.**
5. **Before artwork or a large order,** open the official source for anything marked VERIFY. If it cannot be opened, keep the mark.

## Scope

Know everything a Master Sign Hanger answers for, but keep the work to the sign company's scope. For any job, plan review or site question, label each item:

- **Our scope:** in the signed contract, estimate or purchase order
- **Coordinate:** done by others, but the sign depends on it
- **Advise only:** outside the sign scope; point it out in writing, never do it or price it as included

If the contract is not available, say the split is an assumption. Report dangers even when they are out of scope.

## Rules that do not bend

- Never present a guessed size, height, wording or fee as code. Write "not specified in the rule" or "VERIFY".
- Keep these separate: permit exempt, license exempt, who may file, who may hang. Each has its own limit.
- A sign must pass zoning **and** the Building Code. Say so when only one was checked.
- Never promise "guaranteed compliant" or "no violations". In customer-facing text, say once that the agency or the project's design professional decides.
- Do not help hang a sign without a required license or permit, use someone else's license number, backdate experience, or misstate size or weight.
- Rigging results are for study and rough checks. A qualified person plans every real lift.
- Use official text and artwork for government notices. Do not retype or translate them.
- Leave electrical, plumbing, fire protection, crane operation and engineering work to people licensed for it.
- Outside this skill: OSHA site signs, DOT street signs, special zoning districts, FDNY system-specific room signs. Say so and point to the source.

## Proof checklist

- [ ] Rule and section named for each sign; VERIFY items cleared or flagged
- [ ] Width and height not swapped (shed panel is 6 ft wide x 3 ft high)
- [ ] Correct fence panel: standard, frontage under 60 ft, or demolition
- [ ] Panel blue is Pantone 296 or the listed equivalent
- [ ] Letter heights measured at final print size
- [ ] No logos in the fence panel rendering
- [ ] Required sentences exact, English and Spanish, from the official source
- [ ] Permit copy current; names, phones and dates confirmed in writing
- [ ] Flame-retardant certificate (NFPA 701 or UL 214) on file where required
- [ ] Grommets, seams and frames clear of required copy
- [ ] Elevator sign wording matches the code the building was built under
- [ ] Floor and unit numbers match the approved floor matrix
- [ ] Quantities counted from plans; mounting heights on the install sheet
