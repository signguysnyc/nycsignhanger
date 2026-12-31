# Business signs: permits, zoning, construction rules

For signs a customer wants (storefront, blade, channel letters, awning, roof, wall). A sign must pass **three separate tests**: zoning, building code, and who may file and hang it. Passing one does not pass the others.

## 1. Decision order

1. **District.** Look up the zoning district, any special district, and landmark status for the address. No district, no size answer.
2. **Zoning:** area, illumination, height, projection, roof and advertising limits (section 3).
3. **Landmarks:** a landmark or historic-district building needs a Landmarks Preservation Commission (LPC) permit before DOB filing. See section 5.
4. **DOB permit needed?** (section 2)
5. **Who files?** (section 2)
6. **Who hangs?** See `sign-hanger-license.md`.
7. **Building Code Appendix H** construction rules (section 4).
8. **Electrical** permit for wired signs, by a licensed electrician. VERIFY scope.

`scripts/sign_calc.py` does the arithmetic for steps 2, 5, 6 and the plastic limits.

## 2. Permits and filing

- **No DOB permit:** a sign painted directly on a building wall or fence, or a wall sign of 6 sq ft or less. DOB's guidance adds "and not illuminated", so treat a small lit sign as needing a permit until DOB says otherwise. Also exempt: for-sale or for-rent ground or temporary signs of 12 sq ft or less on the premises; temporary holiday, demonstration, civic or charitable signs; temporary construction signs covered by BC 3301. Full list: Admin. Code 28-105.4.5. **Zoning still applies to exempt signs.**
- **Everything else** is filed in DOB NOW: Build.
- **Annual illuminated sign permit:** may also be needed when a sign is illuminated **and** extends past the building line. Renewed every year; owners are billed automatically.

**A licensed sign hanger may file without an engineer or architect only if all of these are true** (1 RCNY 105-04):

| Limit | Value |
|---|---|
| Type | Wall-mounted, accessory (business) sign |
| Face | 150 sq ft or less |
| Projection | 18 in or less from the building face |
| Height | Entire sign below the second-story ceiling height |
| Weight | 300 lb or less in total, even if built in stages |
| Anchors | Mechanical, 12 in on center, at least 4, able to hold 5 times the sign's weight |

**Structural work changes this:** if the job needs structural work beyond a frame or support that only keeps the sign rigid, a registered design professional must design all the structural plans (1 RCNY 105-04(d)(6)), even when every limit above is met.

Rooftop signs, marquees, digital signs, and signs projecting more than 18 in over the street line always need a registered design professional. **Do not confuse 300 lb (filing) with 1,200 lb (Special license to hang).**

**Local Law 15 of 2026: existing business signs.** Three separate things, each with its own test (DOB page, checked 2026-12-22):

| Relief | Who qualifies |
|---|---|
| **No new violations** for work without a permit and other applicable violations, through February 8, 2028 | Accessory signs that existed on or before February 9, 2025. Not signs that are an imminent danger or that DOB finds ineligible. Off-site advertising generally not covered |
| **Civil penalty waiver** for violations issued on or after December 28, 2017 | Accessory sign on the same lot, 150 sq ft or less on one face, 1,200 lb or less. Apply on form L2 (revision 03/26), option "Accessory Sign Penalty Waiver (ASPW)" |
| **Permit help and DOB permit fee waiver**, through August 7, 2028 | People whose accessory-sign violation judgments were resolved by payment on or after June 1, 2006. Includes a preliminary zoning review within 7 days |

The fee waiver is **not** open to every storefront. None of this makes an illegal or unsafe sign legal, covers a new sign, or cancels a summons already issued: the owner should still attend the hearing.

## 3. Zoning limits

**Area:** street frontage in feet x multiplier, then apply the cap. The smaller number wins. Caps are per interior or through lot; on a corner lot they apply to each frontage. All signs on the lot count toward the total. A ground-floor establishment may be treated as its own zoning lot (ZR 32-64).

| District | Not illuminated | Illuminated | Max height above curb |
|---|---|---|---|
| C1, C2 | 3 x frontage, cap 150 sq ft | 3 x frontage, cap 50 sq ft | 25 ft |
| C3 | 50 sq ft | None listed | 25 ft |
| C5-1, C5-2, C5-3, C5-5 | 3 x frontage, cap 200 sq ft | None listed | 25 ft |
| C4, C5-4, C7, C6 except C6-5 and C6-7 | 5 x frontage, cap 500 sq ft | 5 x frontage, cap 500 sq ft | 40 ft |
| C6-5, C6-7 | No limit | No limit | No limit |
| C8 | 6 x frontage, 750 sq ft per sign | 5 x frontage, 500 sq ft per sign | 40 ft; 58 ft if unlit or indirectly lit |
| M1, M2, M3 | 6 x frontage, 1,200 sq ft per sign | 5 x frontage, 500 sq ft per sign; indirect light 750 | 40 ft; 75 ft if unlit or indirectly lit |
| M districts that allow residences or artists' quarters | 6 x frontage, 750 sq ft per sign | 5 x frontage, 500 sq ft per sign | Same as above |

**"None listed"** means the illuminated-sign sections (ZR 32-643 to 32-645) give those districts no allowance. Treat lit signs there as not permitted, apart from the small window signs below, unless DOB, a special district rule or a design professional says otherwise.

Example: C2 store, 30 ft frontage, lit sign. 3 x 30 = 90, cap 50. Answer: 50 sq ft.

- **Flashing signs:** listed only for C4, C5-4, C6 (not C6-1A), C7, C8 and M districts. C1 and C2 list non-flashing only.
- **Window signs:** illuminated, non-flashing business signs in a window are outside the area limit when they total 8 sq ft or less on the lot, 3 per window at most.
- **Projection over the street line:** 12 in; 18 in for double- or multi-faced signs; 8 ft only in C6-5 and C6-7. In M1-5B, M1-5M and M1-6M, some unlit ground-floor business signs may project 40 in, with conditions (ZR 42-642).
- **Building Code limit over the sidewalk** (BC 3202.2.1.8): projecting signs may extend up to 10 ft past the street line, with a setback from the curb, but zoning is usually far stricter. **No permanent projecting signs** on parts of some streets, including 5th Avenue (Washington Square North to 110th Street), 34th Street (Park to 7th Avenue), Madison Avenue (23rd to 96th Street) and 57th Street (Lexington to Broadway). More streets are listed, some for lit signs only, in Manhattan and other boroughs: always check the full list.
- **Awnings and canopies:** unlit, 12 sq ft, letters 12 in high at most, name or address only.
- **Marquees** (outside C6-5, C6-7): up to 48 in above and 12 in below.
- **Above the roof:** wall signs may not pass the parapet or roof, except a vertical sign 28 in wide or less, up to 15 ft above roof level.
- **Roof signs:** prohibited in C1 through C7 districts listed in ZR 32-657. C8 is not on that list.
- **Advertising (off-site) signs:** in commercial districts, only C6-5, C6-7 and C8. In M districts, never lit or flashing; indirect light only.
- **Highways and parks:** no new advertising sign within 200 ft and in view of an arterial highway or a park of half an acre or more. In C6-5, C6-7 and C8, business signs in that zone are capped at 500 sq ft.
- **Dense districts:** in C1 or C2 mapped with R9 to R12 equivalents, and in C4-6, C4-9, C4-11 and C4-12, business signs must fit a band 3 ft high with its base no higher than 17 ft above the curb.
- **Mixed buildings, second floor:** signs must be unlit and below the third floor.
- **Near a residence district or park boundary:** extra limits (ZR 32-671).
- **Not covered here:** special zoning districts. Always check for one at zr.planning.nyc.gov: its rules replace these.

### Residence districts, R1 to R12 (ZR 22-20)

A commercial overlay (C1 or C2 mapped in an R district) follows the commercial rules above, not these.

| Sign | Limit |
|---|---|
| Home nameplate | 1 per unit, 1 sq ft, name or address or permitted occupation |
| Apartment or non-residential building | 1 identification sign, 12 sq ft. Awning letters 12 in high at most |
| Community facility (not hospital) | Also 1 bulletin board, 16 sq ft |
| Hospital | 25 sq ft or 15% of frontage in feet per frontage, whichever is less; plus a directory up to 50 sq ft. May be lit, not flashing |
| For sale or rent | 12 sq ft. On vacant land, 15 ft from the street line and 6 ft from other lot lines |
| Parking entrance | 2 sq ft per entrance or exit, 7 ft above curb at most |

Height: not above the ground-floor ceiling or 20 ft above the curb, whichever is less. Projection: 12 in over the street line. One sign per use or building, or one per street on corner and through lots. Unlit only, except hospitals.

## 4. Building Code Appendix H (2022)

| Topic | Rule | Section |
|---|---|---|
| Placement | Never block exits, fire escapes, required light or air, exit signs or traffic signs; nothing attached to fire escapes | H101.1, H103.1 |
| Fire access | Signs over openings the Fire Department needs must have access panels | H103.2 |
| Yearly inspection | Owner has each permitted sign inspected at least once every calendar year | H105.2 |
| Working stress | Wire rope 25% of ultimate; chains, cables, guys, rods one-fifth | H105.5 |
| Lit cabinets | Wiring at least 2 in from the facing | H106.1.1 |
| Reflectors | At least 10 ft above ground or sidewalk | H106.4 |
| Internally lit signs | Approved plastic up to 200 sq ft | H107.1.2 |
| Moving signs | Fail-safe against falling or shifting the center of gravity more than 15 in | H108.1 |
| Ground signs | Bottom at least 3 ft above grade | H109.2 |
| Roof signs | 7 ft clear below, 5 ft between supports, 6 ft back from wall face | H110.2, H110.3 |
| Wall signs | Anchors at least 3/8 in diameter, 5 in deep; no wood blocks except on wood buildings; never on an unbraced parapet | H111.2 |
| Projecting signs | Bolts 5/8 in; rods 3/8 in with turnbuckles; supports at least 45 degrees from horizontal; no staples or nails | H112.2 |
| Projecting, face over 30 sq ft | Two supports per side, 8 ft apart at most | H112.2 |
| Projecting sign service loads | 300 lb vertical, 100 lb horizontal | H112.5 |
| Marquee signs | Nothing past the fascia, with exceptions | H113.3 |
| Fabric signs | NFPA 701 or UL 214; same fabric 12 months at most; UL and date decals; open weave over 500 sq ft on a wall | H114.2 |
| Temporary signs | Down within 30 days or at once if damaged; combustible ones at most 12 in over the street | H116 |

**Projecting sign thickness (H112.6):** 1 ft projection = 4 ft thick; 2 ft = 3.5; 3 ft = 3; 4 ft = 2.5; 5 ft = 2.

**Fully noncombustible:** always inside the fire districts, and always for projecting and marquee signs. Outside them: ground signs over 25 ft or 2,500 sq ft, roof signs over 65 ft or 1,500 sq ft, wall signs over 500 sq ft.

**Approved plastic on noncombustible signs not lit from inside** (H107.1.3; lit from inside, the 200 sq ft limit above applies)**:** first 150 sq ft may be all plastic. Above that, ground and wall signs add 50% of the excess (cap 1,050 sq ft); roof, projecting and marquee signs add 25% (cap 575 sq ft).

## 5. Landmarks and historic districts (LPC staff-level rules, 63 RCNY 2-13)

LPC staff can approve a sign that meets all of these. Anything else goes to a public hearing. Zoning still applies, and the stricter limit wins.

| Item | Limit |
|---|---|
| Sign band | Lettering or panel covers 90% of the band at most, with an open border |
| Panel material | Wood, metal or opaque glass |
| Raised letters | 18 in high, 2 in deep. On a panel, 4 in total |
| Letters on a metal channel | Channel 1 in high at most, not past the facade |
| Vinyl or paint on glass | 20% of each pane area at most |
| Blade (bracket) sign, industrial district | 24 x 36 in, 40 in projection |
| Blade sign, commercial district | 18 x 24 in, 18 in projection |
| Blade sign, residential district | 12 x 18 in, 12 in projection |
| Blade thickness | 2 in, or 3 in with raised letters |
| Number of blades | 1 per storefront; corner stores may qualify for 2 |

- **Lighting allowed:** small fixtures lighting the sign from outside, concealed cove lighting, halo-lit letters with a hidden source.
- **Not allowed at staff level:** outside signs lit from within, including light through letter faces or sides; lit strips outlining windows; vividly bright colors.
- **Neon-style inside a window:** 1 per display window, not flashing, 6 in behind the glass, 15% of the glass area at most.
- **Attachment:** never to cornices, historic storefront framing or cast iron. On plain masonry, anchor through mortar joints.
- **No LPC permit:** interior signs more than 18 in behind the glass; sandwich boards; replacing approved window lettering, or a banner on an approved bracket; replacing the face of an existing box sign.
- **Application:** through LPC's Portico system, with photos, dimensioned elevation and section, installation detail, colors and materials.

LPC proposed changes to its storefront and awning rules (hearing November 17, 2026), including barring lettering on awnings that are not at a storefront. VERIFY whether they were adopted. Sign rule 2-13 was not in that proposal.
