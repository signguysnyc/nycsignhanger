# Business signs: permits, zoning, construction rules

For signs a customer wants (storefront, blade, channel letters, awning, roof, wall). A sign must pass **three separate tests**: zoning, building code, and who may file and hang it. Passing one does not pass the others.

## 1. Decision order

1. **District.** Look up the zoning district, any special district, and landmark status for the address. No district, no size answer.
2. **Zoning:** area, illumination, height, projection, roof and advertising limits (section 3).
3. **Landmarks:** a landmark or historic-district building needs a Landmarks Preservation Commission permit before DOB filing. VERIFY its sign rules with LPC.
4. **DOB permit needed?** (section 2)
5. **Who files?** (section 2)
6. **Who hangs?** See `sign-hanger-license.md`.
7. **Building Code Appendix H** construction rules (section 4).
8. **Electrical** permit for wired signs, by a licensed electrician. VERIFY scope.

`scripts/sign_calc.py` does the arithmetic for steps 2, 5, 6 and the plastic limits.

## 2. Permits and filing

- **No DOB permit:** a sign painted directly on a building wall or fence, or a wall sign of 6 sq ft or less. DOB's guidance adds "and not illuminated", so treat a small lit sign as needing a permit until DOB says otherwise. Temporary construction signs covered by BC 3301 are also exempt. Full list: Admin. Code 28-105.4.5. **Zoning still applies to exempt signs.**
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

Rooftop signs, marquees, digital signs, and signs projecting more than 18 in over the street line always need a registered design professional. **Do not confuse 300 lb (filing) with 1,200 lb (Special license to hang).**

**Local Law 15 of 2026.** Through February 8, 2028, DOB will not issue work-without-permit and other applicable violations for accessory signs that existed on or before February 9, 2025, unless the sign is an imminent danger or otherwise excluded. The law also waives permit fees connected with installing an accessory sign for eligible owners. VERIFY eligibility on DOB's page before quoting it. It does not make an illegal sign legal, and it does not cover new signs.

## 3. Zoning limits

**Area:** street frontage in feet x multiplier, then apply the cap. The smaller number wins. Caps are per interior or through lot; on a corner lot they apply to each frontage. All signs on the lot count toward the total. A ground-floor establishment may be treated as its own zoning lot (ZR 32-64).

| District | Not illuminated | Illuminated | Max height above curb |
|---|---|---|---|
| C1, C2 | 3 x frontage, cap 150 sq ft | 3 x frontage, cap 50 sq ft | 25 ft |
| C3 | 50 sq ft | VERIFY | 25 ft |
| C5-1, C5-2, C5-3, C5-5 | 3 x frontage, cap 200 sq ft | VERIFY | 25 ft |
| C4, C5-4, C7, C6 except C6-5 and C6-7 | 5 x frontage, cap 500 sq ft | 5 x frontage, cap 500 sq ft | 40 ft |
| C6-5, C6-7 | No limit | No limit | No limit |
| C8 | 6 x frontage, 750 sq ft per sign | 5 x frontage, 500 sq ft per sign | 40 ft; 58 ft if unlit or indirectly lit |
| M1, M2, M3 | 6 x frontage, 1,200 sq ft per sign (750 where the M district allows residences) | 5 x frontage, 500 sq ft per sign | 40 ft; 75 ft if unlit or indirectly lit |

Example: C2 store, 30 ft frontage, lit sign. 3 x 30 = 90, cap 50. Answer: 50 sq ft.

- **Flashing signs:** not allowed in C6-1A; for C1 and C2, VERIFY.
- **Window signs:** illuminated, non-flashing business signs in a window are outside the area limit when they total 8 sq ft or less on the lot, 3 per window at most.
- **Projection over the street line** (commercial): 12 in; 18 in for double- or multi-faced signs; 8 ft only in C6-5 and C6-7.
- **Awnings and canopies:** unlit, 12 sq ft, letters 12 in high at most, name or address only.
- **Marquees** (outside C6-5, C6-7): up to 48 in above and 12 in below.
- **Above the roof:** wall signs may not pass the parapet or roof, except a vertical sign 28 in wide or less, up to 15 ft above roof level.
- **Roof signs:** prohibited in C1 through C7 districts listed in ZR 32-657. C8 is not on that list.
- **Advertising (off-site) signs:** in commercial districts, only C6-5, C6-7 and C8.
- **Highways and parks:** no new advertising sign within 200 ft and in view of an arterial highway or a park of half an acre or more. In C6-5, C6-7 and C8, business signs in that zone are capped at 500 sq ft.
- **Dense districts:** in C1 or C2 mapped with R9 to R12 equivalents, and in C4-6, C4-9, C4-11 and C4-12, business signs must fit a band 3 ft high with its base no higher than 17 ft above the curb.
- **Mixed buildings, second floor:** signs must be unlit and below the third floor.
- **Near a residence district or park boundary:** extra limits (ZR 32-671).
- **Not covered here:** Residence districts (ZR 22-30) and special districts. VERIFY at zr.planning.nyc.gov.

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

**Approved plastic on noncombustible signs:** first 150 sq ft may be all plastic. Above that, ground and wall signs add 50% of the excess (cap 1,050 sq ft); roof, projecting and marquee signs add 25% (cap 575 sq ft).
