# Scheme catalogue: what is verified and where
Checked 27 Nov 2026 against government sources (PIB, Ministry sites, Karnataka corporation sites, the Board's governing law as reported by CAG). Rules change; the app tells users to confirm at a CSC or Seva Sindhu. The data lives in the `SC` array in `index.html`; each card shows its source, date and level.

| Scheme | Level | What was checked | Source | Not verified |
|---|---|---|---|---|
| PM Vishwakarma | Official | 18 trades incl. tailor, carpenter, mason; age 18+; one member per family; no government employee in the family; no similar government self-employment loan in the past 5 years; toolkit ₹15,000; ₹500/day training; loans ₹1 lakh (18 months) and ₹2 lakh (30 months) at 5%; CSC registration with Aadhaar biometrics | PIB document (Sep 2025) | Ration card as a document comes from the SIDBI guide, not the PIB page; the 5-year rule's exact reach (does Mudra count?) |
| Construction Workers Welfare Board (Karnataka) | Official | Age 18 to under 60; 90 days of construction work in the last 12 months; Form V with employment certificate; pay slip or muster roll as proof | BOCW Act s.12 and Karnataka rules, as stated in the CAG performance audit (2025) | Renewal period (audit says yearly, myScheme FAQ mentions 3 years); toolkit scheme conditions; current document list at the Board |
| PM MUDRA | Official | Shishu to ₹50,000, Kishore to ₹5 lakh, Tarun to ₹10 lakh, Tarun Plus to ₹20 lakh (only after repaying a Tarun loan, from 24.10.2024); no collateral; banks, NBFCs, MFIs | financialservices.gov.in, PIB | Interest rates and lender documents (lender-specific) |
| PMEGP | Official (PIB) | General 25% rural / 15% urban; special categories 35% / 25%; contribution 10% / 5%; max project ₹50 lakh manufacturing, ₹20 lakh service; age 18+; new units only | PIB releases (2018, 2023, 2025) | 8th-standard threshold (older PIB release); document list; whether current rules changed in 2026 |
| KMDC Self-Employment Scheme | Official | 33% of unit cost or ₹1 lakh subsidy; minority; age 18 to 55; family income up to ₹6 lakh; no government employee in family | kmdc.karnataka.gov.in | Whether the scheme is open this year |
| Shramashakthi | Official | Up to ₹50,000 at 4%, 36 instalments, 50% back-end subsidy if 50% repaid in 36 months; minority traditional artisans | kmdc.karnataka.gov.in | Whether the scheme is open this year; full eligibility list was cut off in the search view |
| PMKVY RPL | Official | Age 18 to 45; prior experience in the job role; Aadhaar and Aadhaar-linked bank account; no fee | NSDC / MSDE | Availability of camps near the worker |
| CMKKY | Official (district NIC page) | Age 18 to 35; free short-term training in about 3,000 job roles; certification and placement help | Bangalore Rural district (NIC) page | Portal address; a third-party site says 15 to 45, so the app uses the official 18 to 35 |
| Community corporation schemes (SC/ST/OBC) | Pointer only | The corporations exist and list self-employment schemes | kvldcl.karnataka.gov.in | All scheme rules. Shown as "ask your corporation" |

Not covered yet: Udyam registration, Stand-Up India, PM SVANidhi, Udyogini (women), SC/ST corporation scheme details, KSFC.

Decisions about the data are in the planning repo's DECISIONS.md (D-017, D-020, D-021).

## Added 2026-11-28
- **Udyam Registration** (verification: partial). Official portal: https://udyamregistration.gov.in/UdyamRegistration.aspx. Portal confirms an Aadhaar number is required. "Free" and "no document upload" come from secondary guides, so the card tells workers to use only the official portal.
- **Stand-Up India** (verification: official). myScheme and PIB: loans of Rs 10 lakh to Rs 1 crore for SC/ST and/or women borrowers aged 18+, new (greenfield) enterprises only. The app checks the SC/ST category only; it does not ask gender, so women are told to ask the bank.
- **Udyogini (KSWDC)**: researched, NOT added. Published sources disagree on income ceiling, age limit and subsidy rate (for example age 18 to 55 in one source, 18 to 45 in another). Needs confirmation at the KSWDC district office and a gender question in the app.

## Added 2026-11-28 (broad sweep: central, Karnataka state, non-government)
Verification: official = confirmed on a government page; partial = only secondary sources or figures differ between sources; none = existence confirmed, rules not checked (card says ask the office).
- Central: e-Shram (official), PM-SYM (official), Atal Pension (official), PMSBY/PMJJBY (official), PM-JAY / Arogya Karnataka (partial, eligibility depends on household records), CGTMSE (partial, ceiling changing, ask bank), PMKVY 4.0 (partial, availability to confirm), NAPS (partial).
- Karnataka: Unorganised Workers Social Security Board (none, sector-wise schemes), Ambedkar Corporation (partial), Devaraj Urs Corporation (partial), Panchavrutthi for Vishwakarma artisans (partial, carpenter only), KSFC interest subsidy (partial), Udyogini (partial, sources disagree on age, income, subsidy), GTTC free training for SC/ST (partial), KMDC community training (partial).
- Non-government / semi-government: RUDSETI (trust, partial), RSETI (bank-run, MoRD funded, official), Jan Shikshan Sansthan (NGO-run, partial, not in every district).
- Not added: KVIB/KVIC loans (PMEGP already covers), Prerana and leather-artisan schemes (not relevant to the five trades), minority-only Shrama Shakthi already present as shrama.
- Rule: every card shows source links and "ask the office" where rules are unverified. Amounts quoted only where a source states them.
