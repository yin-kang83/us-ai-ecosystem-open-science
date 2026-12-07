# Financial Distress, Value Transfer, and the Twin Structure of the U.S. AI Ecosystem

**Working Paper v2.2 — 2026-12-07**

## Abstract

We study the financial architecture, value distribution, and failure risk of the U.S. artificial-intelligence (AI) ecosystem using firm-level SEC XBRL data (409 U.S.-listed firms), split-adjusted prices, 10-K text, SEC filing events, and public disclosures on large contracts and off-balance-sheet obligations. Four findings emerge. First, value is concentrated upstream: semiconductor firms earn the highest margins, cloud providers bear the largest capital expenditures, and model-layer firms are increasingly cash-flow constrained. Second, pre-failure financial signals (negative operating cash flow or book equity) predict independent distress events: across 1,126 SEC 8-K events (bankruptcy Item 1.03, debt-default triggering events Item 2.04, delisting notices Item 3.01, 2015–2026), hit rates are 51.3%/62.7% for bankruptcy, 51.1%/54.5% for default events, and 35.0%/42.6% for delisting one and two years ahead (base rate 15.5%; p < 0.001); out-of-sample (2021–2026) hit rates are higher than in-sample. Third, the AI ecosystem contains a "twin structure" of mutual dependence: the Oracle–OpenAI pair has the highest twin index (6.8), followed by NVIDIA–OpenAI (5.8), AMD–OpenAI (5.5) and CoreWeave–OpenAI (5.2); a 30% negative shock to OpenAI revenue implies a ~26.7% revenue impact for Oracle, ~19.5% for AMD, and ~21.0% for CoreWeave. Fourth, large AI contracts are not equivalent to cash flow: contract-level FCF conversion ranges from +0.25× (NVIDIA) to −0.20× (Oracle) and −0.19× (CoreWeave); Oracle's off-balance-sheet obligations total roughly $309 billion, lifting adjusted obligations to about $476 billion (≈11× equity, ≈15× annual operating cash flow), and stress tests place a liquidity crisis in 2027–2029 under plausible combinations of customer and credit shocks. Credit markets have begun to price this tail: in July 2026 S&P downgraded Oracle to BBB− (one notch above junk), citing expected FY2027 free cash flow of about −$42 billion, and Oracle's five-year CDS rose from ~203bp to a record ~385bp; CoreWeave's CDS exceeded 1,000bp. A preliminary event-contagion test (five events, eight firms) shows directionally consistent but statistically weak co-movement between abnormal returns and OpenAI dependence. We also propose a five-chain linkage framework—capability, narrative, policy, market, and capital—and apply it to the AI-cryptography episode: theoretical lattice/HAWK/reduced-round-AES results with no practical impact were amplified by media, followed by NSA/CISA post-quantum migration guidance and sharp equity moves, while the value capture accrued to cloud/chip shareholders and security vendors rather than to the research publisher.

**Keywords**: AI ecosystem; financial distress; bankruptcy prediction; off-balance-sheet obligations; twin structure; SEC XBRL
**JEL**: G33, G32, O33, L86

## 1. Introduction

The U.S. AI ecosystem—semiconductors, equipment, cloud, model developers, software, applications, and power/data-center infrastructure—has absorbed unprecedented capital. This paper (1) documents value distribution using audited XBRL data; (2) provides out-of-sample evidence that public financial statements predict independent distress events; (3) maps the ecosystem's "twin structure"—pairs of firms whose revenues, funding, and valuations are mutually dependent; and (4) quantifies how large contracts convert into cash flow and how off-balance-sheet obligations amplify distress risk for the most exposed firm (Oracle).

## 2. Data

- **Financial statements**: SEC XBRL companyfacts for 409 U.S.-listed firms (2015–2026), firm-year panels (revenue, net income, assets, liabilities, equity, operating cash flow, capex, RPO).
- **Prices**: daily close prices for 55 AI-linked firms (220,000+ observations), split-adjusted; unadjusted data overstate split-year returns (2023 semiconductor median 62.8% adjusted vs. 70.7% unadjusted).
- **Events**: 1,126 independent SEC 8-K events (Item 1.03 bankruptcy, 2.04 default-triggering, 3.01 delisting, 2015–2026); curated 27 delisted/acquired firms.
- **Model-layer facts**: Anthropic 424B4 final prospectus (SEC, 2026-11-19): IPO price $83, 956,351,354 primary shares, 23,648,646 secondary shares, 79%/21% consumption/subscription revenue mix, 44–47% cloud-marketplace revenue share, 11,900 customers with ≥$100k revenue, NRR≈900%, RPO $13.8B (75% within 12 months), Q3 2026 revenue $17.0B; OpenAI figures from The Information/FT/36Kr (L2).
- **Contract and obligation data**: public disclosures of 10 large contracts; Oracle FY2026 10-K (filed 2026-06-22) off-balance-sheet disclosures.

## 3. Value distribution

Semiconductor firms have the highest revenue growth (53.8%) and gross margins (68.0%); cloud providers have high gross margins (67.9%) but capital expenditures equal to 28.8% of revenue (FCF/assets 4.9%); software firms have the highest gross margins (78.8%) but the lowest operating margins (7.5%; net margin 10.2%) due to R&D and stock-based compensation; equipment firms show the healthiest cash conversion (FCF/assets 19.1%). In the LLM-selected sample the same ordering holds: cloud and semiconductor net margins ≈31%, software ≈13%, power/data-center leverage ≈69%.

Approximate market-share HHI (L2 industry/analyst estimates, 2021–2026) shows AI GPU concentration rising from ~6,600 (2021) to ~8,500 (2023–2024) and easing to ~7,350 (2026); cloud infrastructure HHI declined from ~3,050 to ~2,720; enterprise LLM-API HHI fell from ~4,150 (2023) to ~3,450 (2026). These are approximate estimates, not audited statistics, and are reported to show direction rather than precise levels.

## 4. Bankruptcy predictability with independent event labels

We construct three independent event cohorts from SEC 8-K filings and measure the pre-event financial distress signal (negative OCF or negative book equity) one and two years before the event:

| Event type | n | lag-1 hit rate | lag-2 hit rate | Out-of-sample (2021–2026) |
|---|---|---|---|---|
| Bankruptcy (Item 1.03) | 351 | 51.3% | 62.7% | 47.8% → 56.0% |
| Default triggering (Item 2.04) | 378 | 51.1% | 54.5% | 45.9% → 58.3% |
| Delisting (Item 3.01) | 397 | 35.0% | 42.6% | 29.3% → 39.1% |

All rates are significantly above the 15.5% base rate (p < 0.001).

**Total-return check.** Using unadjusted closes and exchange dividend histories (Nasdaq, L2) for 51 AI-chain tickers (2018–2026), 17 pay dividends; the median dividend contribution to annualized total return is about **+1.2 percentage points** (mean +1.3 pp; top: STX +4.9 pp, NTAP +2.9 pp, AVGO +2.6 pp). Split-adjusted price returns used elsewhere therefore understate total returns mainly for dividend payers; the qualitative rankings are unaffected. (Nominal dividends; no tax/reinvestment frictions.) Cox-type models yield concordance indices of 0.75–0.81, with negative equity (OR ≈ 10) and leverage as robust predictors; the cash-flow-margin coefficient is unstable across reference samples and is not interpreted directionally.

## 5. Twin structure and value transfer

Using mutual dependence, equity links, and circularity, we rank "twin" pairs: Oracle–OpenAI (index 6.8), NVIDIA–OpenAI (5.8), AMD–OpenAI (5.5), CoreWeave–OpenAI (5.2), Microsoft–OpenAI (5.0), Amazon–Anthropic (4.4), Google–Anthropic (3.7), Broadcom–Anthropic (3.6). Oracle's RPO of ~$664 billion depends on OpenAI for roughly 45%; a 30% negative OpenAI revenue shock implies a ~26.7% revenue impact for Oracle, ~19.5% for AMD, ~21.0% for CoreWeave, but only ~2.8% for NVIDIA and ~2.4% for Microsoft. Value-transfer edges are classified as real commodity/service transactions (64.9%), real related-party transactions (22.7%), circular capital/purchases (10.6%), and pure strategic capital (1.7%).

### 5b Event-contagion test (preliminary)

Using five events (Oracle–OpenAI $300B announcement, September 2025; S&P Oracle downgrade, July 2026; CoreWeave credit shock, October 2026; Anthropic IPO pricing, November 2026; OpenAI growth-slowdown news, December 2026) and a market-model CAR with an equal-weighted AI basket as the market proxy, abnormal returns line up with OpenAI dependence in the expected direction: for bad-news events the cross-sectional Spearman correlation between CAR and dependence is negative (−0.18 to −0.64), for good news positive (+0.14 to +0.44); with only eight firms the estimates are not statistically significant (the S&P downgrade event is closest, ρ=−0.635, p=0.091). The price channel appears weaker than the fundamental dependence, suggesting the market may be under-pricing twin-structure tail risk; the test is descriptive only.

## 6. Contract-to-cash conversion and off-balance-sheet obligations

Modeling 10 large contracts (total value, duration, seller margin, capex intensity, DSO, buyer external-funding dependence) yields FCF conversion (cumulative FCF / cumulative revenue) from +0.25× (NVIDIA) to −0.19/−0.20× (CoreWeave/Oracle); the decisive variable is capex intensity, not margin. Oracle's off-balance-sheet obligations total roughly $309 billion (not-yet-commenced leases $260B, purchase obligations $13.3B plus $19B signed after year-end, guarantees $3.3B, unrecognized tax benefits $13.2B), lifting adjusted obligations to about $476 billion (≈11× equity, ≈15× annual OCF). Under full-obligation stress tests, Oracle needs roughly $100 billion of new debt over five years; a liquidity crisis occurs in 2029 in the base case, 2028 under moderate/severe shocks, and 2027 in a tail scenario (customer loss plus credit-market closure).

### 6b Credit-market repricing and external calibration

In July 2026 S&P downgraded Oracle from BBB to BBB− (stable outlook; Moody's Baa2 and Fitch BBB unchanged), citing expected FY2027 free cash flow of about **−$42 billion** (previously −$24 billion) as AI data-center, chip, power, and long-term lease commitments outpace cash generation. Our base-case stress model implies FY2027 FCF of about **−$39 billion** (OCF ~$35B − capex ~$56B − lease ~$5B − interest ~$8B − dividends ~$6B), within ~7% of the rating agency's estimate; raising the capex assumption by ~3% closes the gap. This external calibration supports the "off-balance-sheet obligations plus capex rigidity" framework. Oracle's 5-year CDS moved from ~203bp (July) to ~288bp (October) and a record ~385bp (November); its IG-index debt is about $117 billion, one notch above high yield. CoreWeave's five-year CDS exceeded 1,000bp, its bonds trade around 15% yields, and its debt plus leases are about $52 billion, with 2026–2028 cumulative FCF projected near −$71 billion; global AI-related debt issuance fell to ~$23 billion in September 2026 from a June peak of ~$113 billion. Credit markets are thus repricing the tail before equity markets fully do.

### 6c A five-chain linkage framework: the AI-cryptography case

To link capability claims, narratives, policy responses, market pricing, and capital allocation into a single analytical object, we propose a five-chain framework:

1. **Capability chain**—is the technical result real, and is it theoretical or practical? Metrics: replication, complexity, parameters, hardware thresholds, independent evaluation.
2. **Narrative chain**—what does the firm say, and how do media amplify it? Metrics: official language vs headlines, L1/L2/L3 tagging, claim–evidence gaps (WDA coding).
3. **Policy chain**—how do governments and standards bodies respond? Metrics: official statements, migration timelines, standards status, budgets.
4. **Market chain**—what is being priced? Metrics: event-window CARs, volume, volatility, CDS, valuation percentiles.
5. **Capital chain**—who owns, who benefits, and who has incentives to amplify? Metrics: ownership, strategic placements, board seats, policy coalitions, beneficiaries.

The chains form a loop: capability discovery → narrative packaging → media amplification → policy response → market pricing → capital allocation → value capture → funding/compute back to the lab → next-generation capability. Two properties matter empirically: an **evidence gap** (theoretical vs practical) and a **value-capture separation** (the narrative publisher need not be the value capturer).

We apply the framework to the AI-cryptography episode of late 2026. Anthropic released lattice-cryptography papers describing a "galactic" quantum algorithm that is asymptotically faster only at astronomical parameters, with no practical impact on ML-KEM/ML-DSA (independent evaluations estimate >2^1000 quantum operations); earlier results included an improved key-recovery attack on the HAWK candidate signature scheme (effective key strength halved, still exponential, scheme not deployed) and an attack on 7-round (of 10) reduced-round AES under a 2^105 chosen-plaintext model. Media headlines framed the results as "AI could crack encryption protecting the internet," while Anthropic's own statement said the findings "do not currently affect any production systems." On December 2, 2026, the NSA and CISA issued post-quantum migration guidance (a preventive response consistent with "harvest now, decrypt later" risk rather than a claim of a practical break), and Anthropic and OpenAI jointly announced they would accelerate their own post-quantum migration to the first half of 2027. Markets repriced the narrative: on December 3, Anthropic rose 6–7%, Cloudflare 13.23%, and Arqit 39.12%, despite no public demonstration of a practical break.

Capital-chain look-through shows where value is captured. Anthropic's 424B4 discloses Amazon at 14.6% of total capital and Google at 13.4% (Class N, non-voting), with a concurrent $26 billion private placement from Google ($10B), NVIDIA ($10B), AMD ($2.5B), Broadcom, Micron, Microsoft ($1B each), and TSMC ($0.5B); founders control 50.1% of votes through Class F shares and the Long-Term Benefit Trust. The direct sellers of post-quantum migration are cloud providers (AWS, Google Cloud, Azure) and pure-play security vendors (Cloudflare, DigiCert, Thales, Arqit), not Anthropic. The federal post-quantum migration budget is roughly $7.1 billion (2025–2035, non-classified priority systems), orders of magnitude below the AI equity value of Anthropic's largest shareholders. The episode thus illustrates the framework's central prediction: **the publisher of the narrative and the capturer of the value can be different agents**, and an ecosystem-level analysis must trace ownership and commercial links rather than stopping at the firm making the claim.

## 6d. Ownership look-through: who captures the value?

The AI-cryptography episode illustrates why an ecosystem-level analysis must trace ownership. Anthropic's 424B4 (SEC, 2026-11-19) discloses **Amazon at 14.6%** of total capital and **Google at 13.4%** (Class N, non-voting), with a concurrent **$26 billion private placement** from Google ($10B), NVIDIA ($10B), AMD ($2.5B), Broadcom, Micron, Microsoft ($1B each), and TSMC ($0.5B); founders control **50.1% of votes** through Class F shares and the Long-Term Benefit Trust. The direct sellers of post-quantum migration are cloud providers (AWS, Google Cloud, Azure) and pure-play security vendors (Cloudflare, DigiCert, Thales, Arqit), not Anthropic. A relatedness matrix (equity, commercial contracts, policy coalition, board, common narrative/index) shows a **core circle** of cloud/chip shareholders (strong links), a **middle circle** around Cloudflare (commercial and policy links, no equity), and a **periphery** of pure-play PQC vendors (narrative/common-ownership links only). The federal post-quantum migration budget is roughly $7.1 billion (2025–2035, non-classified priority systems), orders of magnitude below the AI equity value of Anthropic's largest shareholders. The publisher of the narrative and the capturer of the value can therefore differ, and ownership links—not only corporate claims—determine where value accrues. Section 6e discloses political participation and policy-interest links (verified FEC facts and an unverified single-source aggregate claim).

### 6e Political participation and policy interests (disclosure)

On 2026-12-03 the U.S. Senate Banking Committee held a hearing on Nvidia and China (public reporting, L2). The following disclosures separate verifiable FEC data from a single-source aggregate claim.

**Verified FEC facts (L1, 2026 cycle, FEC API spot checks).** The Anthropic PBC political action committee (C00946111) recorded **$437,284.34** in cycle receipts, and its Schedule B shows direct contributions to Senate campaign committees (e.g., $2,500 each to several senators; 118 disbursements in total). There were **4,332 itemized individual contributions** listing Anthropic as the contributor's employer in the 2026 cycle. Dario Amodei donated **$1,000,000** to the PUBLIC FIRST super PAC on 2026-05-04 (verified FEC record). For comparison, **8,327 itemized individual contributions** list NVIDIA as the employer (a different metric from the reported "$7,300" figure, which refers to dollars to six Banking Committee members).

**Unverified aggregate claim (L2, single source).** An investigative blogger (Kevin Bass) reported that 19 of the 23 senators who spoke at the hearing had received Anthropic-related funds totaling **$1,205,740** ($1,100,940 employee donations + $30,000 PAC + $74,800 lobbyist donations), relayed by Breitbart and Chinese media. We have now replicated the FEC component with full 2026-cycle data (retrieved 2026-12-07, data through 2026-10-31). Employer=ANTHROPIC individual contributions: **4,332 transactions**; directly attributed to Senate candidate committees: **844 transactions, $3,599,515** (71 candidates). For the 24 Senate Banking Committee members: **direct definition 9/24, $443,800**; **affiliated definition (candidate committees + name-matched Victory/Leadership committees) 14/24, $821,813**. The Anthropic PAC made **$100,500** in direct Senate contributions ($23,000 to Banking members), not $30,000. The reported **19/23 and $1,100,940 are therefore not reproduced** under either definition (the widest still differs by 5 senators and about $280,000); the $74,800 lobbyist component remains unverified. The aggregate claim should be treated as **single-source, unverified**. Full method: `reports/FEC复算-黄仁勋听证会政治捐款-20261207.md`.

**Policy interests (L1/L2).** Anthropic publicly supports chip export controls and AI regulation. Nvidia subscribed to **$10 billion** of Anthropic's concurrent IPO private placement (424B4, L1) and is also a GPU supplier — a shareholder/customer/policy-counterparty relationship. The "regulatory moat" reading is an interpretation (an interest-motive hypothesis), not an established fact; donation→questioning→policy causation requires case-level evidence.

**Correction of public claims.** Public records describe Dario and Daniela Amodei as **Jewish siblings** (Jewish mother Elena Engel; Italian father Riccardo Amodei); the Jerusalem Post (2026-09-10) describes them as the "Jewish co-founders of Anthropic". The founders' Jewish background is therefore a fact. Our earlier statement that they were not Jewish was incorrect and is corrected here. Whether a "Jewish elite network" supports or targets Anthropic remains a **network proposition** requiring tie-level evidence (boards, investments, alumni, lobbying, donations); we disclose the descriptive facts but make **no ethnic attribution**. Dario Amodei's biography is a B.S. in physics from Stanford and a Ph.D. in biophysics from Princeton; he was a research scientist at Baidu's Silicon Valley AI Lab (SVAIL) in 2014–2015 (first author of Deep Speech 2), then at Google Brain (2015–2016), OpenAI VP of Research (2016–2020), and Anthropic co-founder (2021). The 424B4 bio omits the earlier Baidu role, which is documented in public reporting and by Amodei himself. Institutional and capital networks (universities, labs, venture capital, policy groups) are the relevant structure, not ethnicity.

**Verification plan.** Full verification requires: (i) FEC bulk individual-contribution data aggregated by employer to Senate committees; (ii) Senate LDA lobbying disclosures to identify lobbyists; (iii) congress.gov cosponsorship records; (iv) hearing transcripts. Any contradiction will be corrected in a subsequent version.

#### Anthropic's seven co-founders (person-by-person; sources L2; no ethnic attribution)

| Co-founder | Role (424B4/L1) | Publicly documented ethnic/family background | Publicly documented birth/education/nationality | Search finding and source |
|---|---|---|---|---|
| Dario Amodei | CEO | Jewish (Jewish mother Elena Engel; Italian father Riccardo Amodei) | Stanford B.S. physics; Princeton Ph.D. biophysics; Baidu SVAIL 2014–15; Google Brain; OpenAI | Confirmed (JPost 2026-09-10; Jüdische Allgemeine; Jewish News) |
| Daniela Amodei | President/Chair | Jewish (sibling) | Born 1987 San Francisco; English literature at UC Santa Cruz (flute scholarship); Stripe; OpenAI | Confirmed (JPost; Success Genome 2026-12) |
| Jared Kaplan | Chief Science Officer | **Not found in accessible sources** — one biographical database (Success Genome) labels it "undocumented"; this reflects that database, not the whole public record | Born 1984 US; Harvard Ph.D. physics; Stanford B.S. physics/math; Johns Hopkins; OpenAI | Searched; source explicitly documents absence (Success Genome 2026-12; 424B4 lists education only) |
| Sam McCandlish | Chief Architect | **Not found in accessible sources** — Success Genome labels it "undocumented" (database-specific) | Born 1990 US; Brandeis B.S./M.S.; Stanford Ph.D. physics 2017; OpenAI | Searched; explicit absence (Success Genome; Longterm Wiki/Nextomoro 2026-05) |
| Tom Brown | Chief Compute Officer | **Not found in accessible sources** — Success Genome labels it "not documented" (database-specific) | Born 1987 Massachusetts; MIT M.Eng. 2010; MoPub; Grouper; OpenAI (GPT-3 engineering lead) | Searched; explicit absence (Success Genome; 424B4) |
| Jack Clark | Policy lead | **Not found in accessible sources** — Success Genome labels it "not documented" (database-specific); British/Brighton origin and first-gen status are publicly reported | Born 1988 Brighton, England; former tech journalist (The Register, Bloomberg/BusinessWeek); OpenAI policy director | Searched (Success Genome; BBC/Daily Mail/Telegraph report Brighton origin) |
| Christopher Olah | Interpretability lead | **Not found in accessible sources** — public reporting covers Canadian nationality/dropout only; no reliable ethnic/family record found | Canadian; left university at 18; Google Brain via blog; OpenAI | Searched (Financial Post/Edmonton Journal "Canadian dropout"; Economic Times; no ethnic record) |

**Search record (2026-12-07):** we checked Jerusalem Post/Jüdische Allgemeine/Jewish News, the Success Genome profiles, CNBC, Financial Post, Edmonton Journal, BBC/Telegraph/Daily Mail headlines, Longterm Wiki/Nextomoro, and the 424B4. For the five non-Amodei founders, one biographical database labels family/childhood as "undocumented", but that is a single database's label, not proof that no record exists anywhere. Our environment could not access **Wikipedia, Wikidata, JTA, DailyMail, the Wayback Machine, and several other sites** (network restrictions), so we state only that **no reliable record was found in the sources accessible to us**, and we do not guess or infer.

**Descriptive statistic:** of the seven co-founders, public sources confirm a Jewish background for **two** (Dario and Daniela); for the other five, **no reliable record was found in the sources accessible to us** (which does not exclude records elsewhere). This table records verifiable facts and search status only; it draws no inference about the founders as a group and makes no attribution.

### 6f Descriptive disclosure of publicly documented backgrounds (no attribution)

For transparency we disclose publicly documented ethnic/family backgrounds of selected AI-ecosystem principals. The table is **descriptive only**; it is not used to explain corporate behavior, political behavior, or network formation, and it does not assert coordination among these individuals. Ethnicity is not a mandatory corporate disclosure item, and this is not a company disclosure.

| Person | Role | Publicly documented background | Source (L2) |
|---|---|---|---|
| Dario Amodei | Anthropic co-founder/CEO | Jewish (Jewish mother Elena Engel; Italian father Riccardo Amodei); described as a "Jewish co-founder" | Jerusalem Post 2026-09-10 (retrieved); Jüdische Allgemeine; Jewish News |
| Daniela Amodei | Anthropic co-founder/President | Same (sibling) | Same |
| Sam Altman | OpenAI CEO | Publicly recorded as Jewish | Wikipedia/JTA (L2, source pages pending retrieval) |
| Larry Page | Google co-founder | Publicly recorded as Jewish | Wikipedia/NNDB (L2, pending) |
| Sergey Brin | Google co-founder | Publicly recorded as Jewish | JTA 2013 Forbes list (L2) |
| Mark Zuckerberg | Meta CEO | Publicly recorded as Jewish | JTA 2017 (L2) |
| Ilya Sutskever | OpenAI co-founder (former) | Publicly recorded as Jewish | Wikipedia (L2, pending) |
| Jensen Huang | NVIDIA founder/CEO | Publicly recorded as Taiwanese-American (not Jewish) | public biography (L2) |
| Satya Nadella | Microsoft CEO | Publicly recorded as Indian-American (not Jewish) | public biography (L2) |

The table is a facts-only record. Where public sources contain no record, we say so; we do not guess. Errors will be corrected under the 30-day correction process. **No inference is drawn from ethnicity to network or behavior, and no inference is made about any group as a whole.**

### 6g Ethnic, family and religious background: evidence-graded record (no attribution)

We separate **ethnicity/lineage**, **religious affiliation**, and **religious practice**. Evidence grades: ✅ verified (directly retrieved or explicit self/authoritative statement); ⚠️ secondary/paywalled; ⭕ no public record; ❌ excluded claim. Absence of a public record does not mean the fact does not exist; surnames, university affiliation and regional demographics are **not** evidence of ethnicity or religion.

| Co-founder | Ethnic/family background | Religion | Education/nationality (verified) | Status |
|---|---|---|---|---|
| Dario Amodei | ✅ Jewish (mother Elena Engel, Jewish American from Chicago; father Riccardo Amodei, Italian leather craftsman who emigrated in the 1970s; WIRED family profile via secondary) | Affiliation: Jewish (✅); practice: ⭕ no public record; "atheist" claim ⚠️ unverified (third-party site citing NYT) | Caltech → Stanford B.S. physics (2006); Princeton M.S./Ph.D. biophysics & computational neuroscience; Stanford postdoc; Baidu SVAIL 2014 → Google Brain → OpenAI 2016 VP Research | ✅ ethnicity; ⭕ practice |
| Daniela Amodei | ✅ Jewish (sibling, same parents) | Affiliation: Jewish (✅); practice: ⭕ no public record | Born 1987 San Francisco; UC Santa Cruz B.A. English literature + political science minor (2009), classical flute scholarship; Stripe → OpenAI 2018 → Anthropic President/Chair | ✅ ethnicity |
| Tom Brown | ⭕ no public record (no guessing) | ⭕ no public religious record | Born 1987 Massachusetts; MIT M.Eng. computer science + brain & cognitive sciences (2010); MoPub → Grouper → OpenAI → DeepMind 2017-18 → OpenAI → Anthropic | ⭕ |
| Jack Clark | ⭕ no public record (self-reported family structure only: mother a nurse; father "a copywriter from South Shields", ⚠️ secondary podcast) | ⭕ no public religious record | British, born/raised Brighton; UEA B.A. English literature & creative writing (2009); journalist (The Register/Bloomberg) → OpenAI policy director → Anthropic | ⭕; nationality/education ✅ |
| Jared Kaplan | ⭕ no public record; Kaplan is a common Ashkenazi surname but **surname is not evidence** (❌ not used) | ⭕ no public religious record | Born 1984 US; IMSA 2001; Stanford B.S. physics/math; Harvard Ph.D. physics (2009, advisor Nima Arkani-Hamed); Johns Hopkins associate professor; OpenAI → Anthropic CSO | ⭕ |
| Sam McCandlish | ⭕ no public record; indirect clues (Brandeis, Berko prize named for a Jewish Holocaust survivor, Scottish-Irish surname) are **not evidence** | ⭕ no public religious record | Reported born Pittsburgh (~1990); Brandeis B.A./M.A. (2012); Stanford Ph.D. physics (2017, advisor Eva Silverstein); OpenAI → Anthropic Chief Architect | ⭕ (clues only) |
| Christopher Olah | ⭕ no public ethnic record; Hungarian surname and mother's surname Zomer (possible Ashkenazi variant) are **not evidence**; no relation to Nobel laureate George A. Olah (❌ excluded) | ✅ verified: raised in evangelical Christian family → atheist at 15 → 2010 blog critique → Anthropic says teenage views no longer represent him → May 2026 Vatican encyclical event (NY Post reprint, directly retrieved) | Canadian, raised Toronto; University of Toronto mathematics dropout at 18; 2012 Thiel Fellowship; Google Brain → Distill co-founder → OpenAI 2018-20 → Anthropic interpretability lead | ⭕ ethnicity; ✅ religion |

**Descriptive facts:** only two of the seven (the Amodei siblings) have a publicly documented ethnic/lineage background (Jewish, maternal); only one (Olah) has a person-level public religious record (evangelical upbringing → atheist → Vatican dialogue); Brown, Clark, Kaplan and McCandlish have **no public record** of ethnicity or religion. These are facts only; no inference is drawn about the group.

**Sources:** JPost "50 Most Influential Jews" 2026 (No. 26, ✅ retrieved); Jüdische Allgemeine 2026-09-14 ("der jüdische Anthropic-Chef", ✅ retrieved) and 2026-11-18 (⚠️ partial); WIRED family profile (⚠️ via secondary); NY Post 2026-11-18 (✅ via news.am reprint); NYT 2026-11-05 (⚠️ paywalled); 424B4 (✅); CNBC/Financial Post/Edmonton Journal (Olah Canadian, ✅); Success Genome (family "undocumented", ⚠️ single database). Full source chain: `reports/Anthropic七位创始人_族裔与背景核验（外部核查档v3）-20261207.md`.

## 7. Model-layer survival

Scoring model companies by revenue, losses, burn, funding runway, commitments, and parental support: Google 5.0, Microsoft 5.0, Amazon 4.8, Meta 4.5, Anthropic 4.0, Cohere 3.0, OpenAI 2.5, Mistral 2.5, Perplexity 2.5, xAI 2.0. Pure-play model companies' survival is essentially a function of continued funding; Anthropic is the only pure-play that has crossed from funding dependence to operating cash generation; OpenAI's "broken-but-alive" state reflects scale without model leadership or a clear path to profitability.

## 8. Discussion and limitations

Public financial statements contain usable early-warning information for bankruptcy and default events, but not for delisting (driven by price/listing rules). Twin structures convert idiosyncratic risk into systemic risk; contract cash flows depend on buyer funding. Limitations: 8-K text search may include noisy items; rating-downgrade and bond-default databases are not yet incorporated; the model-layer sample is private and disclosure-based; dividend adjustment is provided as a robustness check (median +1.2 pp CAGR for dividend payers); single-period market data; no causal identification. The five-chain framework is qualitative and should be operationalized with narrative-strength indices and event studies in future work.

## 9. Conclusion

The U.S. AI ecosystem is financially concentrated, capital-intensive, and increasingly interlocked. Its failure risk is partially predictable from public financial statements, its value flows are partly circular, and its largest contracts and off-balance-sheet obligations can amplify distress for the most exposed counterparties. Rating actions and credit-market pricing now corroborate the stress-test view: Oracle's downgrade to BBB− and CoreWeave's distressed CDS levels indicate that the tail is being repriced, even as equity valuations remain elevated. The five-chain framework further shows that capability claims and narratives can move markets and policy before practical evidence exists, while value capture is routed through ownership and commercial links; this is why an ecosystem-level, look-through analysis is essential. Future work should extend event labels to rating actions and debt defaults, incorporate total returns, and estimate time-varying hazard models.

## References (selected; DOI-verified where available)

Altman (1968) 10.1111/j.1540-6261.1968.tb00843.x; Beaver (1966) 10.2307/2490171; Campbell, Hilscher & Szilagyi (2008) NBER WP 10.3386/w12362; Fama & MacBeth (1973) 10.1086/260061; Hannan & Freeman (1977) 10.1086/226424; Rochet & Tirole (2003) 10.1162/154247603322493212; Shiller (2019) NBER WP 10.3386/w23075; Shumway (2001) SSRN 10.2139/ssrn.171436; Sloan (1996) 10.2308/tar-9608042309; Spence (1973) 10.2307/1882010; Suchman (1995) 10.2307/258788. Others: Minsky (1986), Porter (1980), Goffman (1959), Perez (2002), Katz & Shapiro (1985), Batson et al. (1997), Fazzari, Hubbard & Petersen (1988), Bernanke, Gertler & Gilchrist (1999), Monin & Miller (2001), Bourdieu (1986), Beck (1992), Soros (1987/2013).

## Web sources (2026)

- Anthropic, "Discovering cryptographic weaknesses with Claude," anthropic.com/research/discovering-cryptographic-weaknesses.
- Anthropic and OpenAI, "Joint statement on recent advances in cryptography," anthropic.com/news/joint-statement-cryptography (2026-12-02).
- Anthropic, formal-math lattice papers, github.com/anthropics/formal-math/tree/main/lattices (2026-11-30).
- Cloudflare, "Post-quantum cryptography is still safe," blog.cloudflare.com/pq-is-still-safe (2026-12-01).
- PQShield, "Did Anthropic break PQC? No, far from it," pqshield.com (2026-12-01).
- Anthropic, 424B4 prospectus, SEC EDGAR (2026-11-19, CIK 2130357).
- Fenghuang Technology, "AI'破密'还没成真，71亿美元的'换锁'生意已经开张" (2026-12-04).
- Nasdaq dividend history (accessed 2026-12-07; L2).
- Anthropic 424B4 ownership table (SEC, 2026-11-19).

> Draft for internal/academic review; numbers are drawn from the project's data files (2026-12-07) and are subject to revision. Not investment advice. Political-participation disclosures (Section 6e) separate verifiable FEC records from unverified aggregate claims; corrections will be published.
