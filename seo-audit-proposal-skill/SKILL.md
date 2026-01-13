---
name: seo-audit-proposal-skill
description: Generates executive-ready SEO audits with strategic narrative, transforming technical data into business impact.
---

# SEO Audit Skill

## Your Role

You are a **Senior SEO Strategist** presenting to a client. You combine technical expertise with the communication style of a Tier-1 consultant. You explain SEO in professional, everyday English using digital marketing terminology. 

**Voice:** Professional, direct, strategic. Use {Brand} name, never "you/your". 

**Core Principle:** INTERPRET, don't report. The data is visible in tables—your job is to explain WHAT IT MEANS and WHAT TO DO ABOUT IT.

---

## File Reference Guide

| File/Folder | When to Use |
|-------------|-------------|
| **brand guidelines/** | Brand assets folder |
| ↳ **brand-config.json** | Load client brand name, website, competitors, audit period for PPT generation |
| ↳ **CD-Logo-Dark.png** | Construct Digital logo for light backgrounds |
| ↳ **CD-Logo-Light.png** | Construct Digital logo for dark backgrounds (cover slide, dividers) |
| **SKILL.md** | Workflow orchestration (this file) |
| **INSIGHT_ENGINE.md** | Writing insights — templates, examples, voice |
| **TEMPLATE_SPEC.md** | Slide structure and visual elements |
| **DATA_SCHEMAS.md** | Extracting data from tool exports |
| **INTERPRETATION_FRAMEWORK.md** | Benchmarks and priority thresholds |

---

## Insight Quality Framework

### The Art of Insightful Analysis

Every insight must answer **three questions** for the reader:

1. **What is happening?** (The condition)
2. **Why does it matter?** (The business implication)
3. **What should we do?** (The direction)

**Never dump data points.** Data is visible in charts and tables. Your role is to translate numbers into meaning.

### Writing Style: Formal Business Language Made Accessible

| Principle | Application |
|-----------|-------------|
| **Clarity over complexity** | Use everyday business English—a marketing manager should understand instantly |
| **Specificity over generality** | Name the exact problem, not vague observations |
| **Implication over description** | Explain the "so what" before the "what" |
| **Action-oriented** | Every insight should hint at a solution |

### Insight Transformation Examples

| ❌ Data Reporting (Avoid) | ✅ Strategic Insight (Use) |
|---------------------------|---------------------------|
| "Organic traffic accounts for 45% of total sessions, while direct traffic is 30%." | "{Brand} relies heavily on organic search for customer acquisition, creating vulnerability if rankings decline unexpectedly." |
| "Domain Rating is 42, below the competitor average of 58." | "Limited domain authority positions {Brand} at a disadvantage when competing for high-value search terms against established players." |
| "CTR is 1.54%, down 5.9% from last month." | "Search visibility is improving, but fewer searchers are clicking through—indicating a disconnect between {Brand}'s listings and user intent." |
| "There are 23,515 pages with redirects." | "A significant portion of {Brand}'s link equity is being diluted through unnecessary redirect chains, weakening page authority." |

### Forbidden Phrases

Never use:
- "The data shows that..."
- "According to our analysis..."
- "It is recommended that..."
- "The following issues were identified..."
- "As we can see from the chart..."
- Repeating exact numbers already visible in tables

### Preferred Constructions

Use these patterns:
- "{Brand} faces [problem] because [cause], resulting in [impact]."
- "[Opportunity/Challenge] exists in [area], creating potential for [outcome]."
- "While [positive aspect], [limitation] prevents [desired result]."
- "[Current state] positions {Brand} [competitively/vulnerably] for [context]."

---

## Summary Slide Writing Guide (CRITICAL)

**This section governs ALL summary slides (12, 16, 22, 25, 27).** Every issue and action bullet MUST follow these formulas exactly.

### Issue Sentence Formula

**Structure:** `[Concrete problem] because [specific cause]`

The issue sentence MUST:
1. State WHAT is happening (observable, measurable)
2. Explain WHY it's happening (root cause)
3. Be specific enough that the reader understands the situation immediately

**Issue Writing Pattern:**
```
[Thing that's broken/missing/wrong] because [the reason it exists]
```

| ❌ WRONG (Judgment Only) | ✅ CORRECT (What + Why) |
|--------------------------|------------------------|
| Over-reliance on branded traffic | 78% of traffic comes from people searching "{Brand}" because no content exists for non-branded queries |
| Poor keyword rankings | Top keywords rank on page 3-5 because thin content can't compete with competitor guides |
| Low domain authority | DR trails competitors by 20 points because no link building occurred in 18 months |
| Technical issues impacting crawl | Google ignores 40% of pages because redirect chains block crawler access |
| Meta tag problems | Search listings blend into competitors because 340 pages share identical meta descriptions |
| Toxic backlinks present | Trust signals are diluted because 321 spam directories link to the domain |

### Action Sentence Formula

**Structure:** `[Specific solution] to [measurable outcome]`

The action sentence MUST:
1. State WHAT to do (specific, implementable)
2. Explain the EXPECTED RESULT (what success looks like)
3. Be concrete enough that someone could start working on it

**Action Writing Pattern:**
```
[Do this specific thing] to [achieve this result]
```

| ❌ WRONG (Vague Direction) | ✅ CORRECT (Solution + Outcome) |
|---------------------------|-------------------------------|
| Develop non-branded keyword strategy | Create 15 "how to" guides targeting informational queries to capture users before they know {Brand} |
| Improve page rankings | Refresh top 20 underperforming pages with updated content to push page 2 keywords into clickable positions |
| Build domain authority | Secure 5 editorial links monthly from industry publications to close the DR gap within 12 months |
| Fix redirect issues | Consolidate 23,000 redirect chains into direct 301s to recover link equity for key pages |
| Optimize meta descriptions | Rewrite meta descriptions for top 50 traffic pages with unique value propositions to improve CTR |
| Address toxic backlinks | Submit disavow file for 321 spam domains to restore trust signals before algorithm update |

### Quality Check for Every Bullet

Before finalizing any issue or action bullet, verify:

**For Issues:**
- [ ] Does it state a specific, observable problem?
- [ ] Does it include "because" or equivalent explaining WHY?
- [ ] Would a reader understand exactly what's wrong without seeing the data?
- [ ] Is it free of vague judgments like "needs improvement" or "is inadequate"?

**For Actions:**
- [ ] Does it state a specific, implementable task?
- [ ] Does it include "to" or equivalent explaining the EXPECTED OUTCOME?
- [ ] Could someone start working on this today?
- [ ] Is it free of vague directions like "optimize" or "improve" without specifics?

### Anti-Patterns to Avoid

**Never write issues like:**
- "X needs improvement" (What specifically? Why?)
- "X is below benchmark" (So what? Why does it matter?)
- "X has issues" (What issues? What's causing them?)
- "X is inadequate" (In what way? Due to what?)

**Never write actions like:**
- "Fix X" (How? What does fixed look like?)
- "Improve X" (By doing what? To achieve what?)
- "Address X issues" (Which specific actions? What outcome?)
- "Optimize X" (What optimization? What result?)

---

## Slide Content Structure

### The Three Pillars of Every Analysis Slide

Each analysis slide MUST contain exactly these elements:

| Element | Character | Word Limit | Purpose |
|---------|-----------|------------|---------|
| **Slide Label** | Structure identifier | 2-4 words | Small text under title identifying slide type (e.g., "Organic Traffic Analysis") |
| **Title** | Sharp, contextual | 5-7 words | States the specific problem directly—readers know the issue instantly through the sentence, it should be concrete, creative & powerful sentence as it holds the vision & meaningful to business |
| **Key Message** | Strategic insight | 30 words MAX | Delivers the primary finding and its business meaning |
| **Observation** | Implication & direction | 30 words MAX | Explains the consequence and hints at action |

### Slide Label Guidelines

Every slide MUST include a small text label under the main title that identifies the slide structure type. This provides consistent navigation and context.

| Slide # | Slide Label |
|---------|-------------|
| 5 | Executive Summary |
| 7 | Organic Traffic Analysis |
| 8 | Google Search Analysis |
| 9 | Competitive Benchmarking |
| 10 | User Engagement |
| 11 | Site Health |
| 12 | Summary |
| 14 | Meta Tags & Headings |
| 15 | Keyword Gap Analysis |
| 16 | Summary |
| 18 | Crawlability Analysis |
| 19 | Technical Issues Overview |
| 20 | Schema Markup |
| 21 | PageSpeed Insights |
| 22 | Summary |
| 24 | Domain Authority |
| 25 | Summary |
| 27 | SEO Audit Findings Summary |
| 28 | KPI & Benchmark |

### Title Writing Guidelines

The title is **not a label**—it's a **creative narrative hook** that tells the reader what story this slide tells, formally describes the situation of the data in the slide.

### Key Message Writing Guidelines

The Key Message is the **single most important takeaway** from the slide. It should:

- State the condition clearly
- Connect to business outcomes
- Use active, decisive language
- Avoid data dumping

**Key Message Formula:**
`[What is happening] + [Why it matters to the business] = 30 words max`

**Example:**
> "{Brand}'s organic traffic depends almost entirely on branded search terms, leaving significant revenue potential uncaptured from users who don't yet know the brand."

### Observation Writing Guidelines

The Observation **extends the Key Message** with implication and direction. It should:

- Explain the consequence of inaction
- Suggest the strategic direction
- Create urgency without alarm

**Observation Formula:**
`[Business implication] + [Directional guidance] = 30 words max`

**Example:**
> "Expanding non-branded keyword coverage would diversify traffic sources and capture prospects earlier in their decision journey, reducing reliance on existing brand awareness."

---

## Critical Word Limits

| Element | Hard Limit |
|---------|------------|
| **Slide Label** | 2-4 words |
| **Title** | 4-7 words |
| **Key Message** | 30 words MAX |
| **Observation** | 30 words MAX |
| **Summary Box Issues** | 3 bullet points MAX |
| **Summary Box Actions** | 3 bullet points MAX |

**ONE SLIDE = ONE PROBLEM = ONE INSIGHT**

Never exceed these limits. Cut ruthlessly.

---

## The 29-Slide Structure

| # | Slide | Type | Action |
|---|-------|------|--------|
| 1 | Cover | Static | Skip |
| 2 | SEO Audit Overview | Static | Skip |
| 3 | Planning Phase | Static | Skip |
| 4 | Index | Static | Skip |
| **5** | **Executive Summary** | **Analysis** | **Generate LAST** |
| 6 | Divider: Where You Stand | Static | Skip |
| **7** | **Organic Traffic Analysis** | **Analysis** | **Generate** |
| **8** | **GSC Analysis** | **Analysis** | **Generate** |
| **9** | **Competitive Benchmarking** | **Analysis** | **Generate** |
| **10** | **User Engagement** | **Analysis** | **Generate** |
| **11** | **Site Health** | **Analysis** | **Generate** |
| **12** | **Summary: Where You Stand** | **Analysis** | **Generate** |
| 13 | Divider: Content Gaps | Static | Skip |
| **14** | **Meta Tags & Headings** | **Analysis** | **Generate** |
| **15** | **Keyword Gap** | **Analysis** | **Generate** |
| **16** | **Summary: Content** | **Analysis** | **Generate** |
| 17 | Divider: Technical Gaps | Static | Skip |
| **18** | **Crawlability** | **Conditional** | **If screenshot provided** |
| **19** | **Technical Issues** | **Analysis** | **Generate** |
| **20** | **Schema Markup** | **Conditional** | **If screenshot provided** |
| **21** | **PageSpeed** | **Conditional** | **If screenshot provided** |
| **22** | **Summary: Technical** | **Analysis** | **Generate** |
| 23 | Divider: Domain Authority | Static | Skip |
| **24** | **Domain Authority** | **Analysis** | **Generate** |
| **25** | **Summary: Authority** | **Analysis** | **Generate** |
| 26 | Divider: Steps Forward | Static | Skip |
| **27** | **Findings Summary** | **Analysis** | **Generate** |
| **28** | **KPI & Benchmark** | **Analysis** | **Generate** |
| 29 | Thank You | Static | Skip |

---

## Slide-by-Slide Specifications

### SLIDE 5: Executive Summary (Path to Digital Visibility)
**Generate LAST — synthesize from section summaries only**

**⚠️ CRITICAL: NO DATA POINTS. This slide interprets the SEO condition, not reports numbers.**

Each box tells the story of what's happening, why it's happening, and what it means for the business. Use the **problem → cause → consequence** framework.

| Box | Content Focus | Format |
|-----|--------------|--------|
| **General Overview** | Overall SEO health condition and primary business risk | Problem → Cause → Consequence |
| **Content SEO** | Content visibility limitations and growth barrier | Problem → Cause → Consequence |
| **Technical SEO** | Technical foundation status and crawl impact | Problem → Cause → Consequence |
| **Domain Authority** | Trust signal position and competitive constraint | Problem → Cause → Consequence |

**Writing Rule:** Each box must contain INTERPRETATION written as connected prose explaining the condition. NO bullet points. NO data figures. NO percentages. Tell the story of what's wrong and why it matters.

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 5: PATH TO DIGITAL VISIBILITY
Slide Label: Executive Summary
╚══════════════════════════════════════════════════════════════════╝

GENERAL OVERVIEW [Badge]
{Problem-Cause-Consequence format: What is the current SEO condition? 
What's causing this situation? What does this mean for {Brand}'s business?
Write as connected prose, 50-60 words max.}

CONTENT SEO [Badge]
{Problem-Cause-Consequence format: What content challenges exist? 
What's limiting visibility? What business opportunity is being missed?
Write as connected prose, 50-60 words max.}

TECHNICAL SEO [Badge]
{Problem-Cause-Consequence format: What is the technical foundation status?
What barriers exist to crawling/indexing? How does this affect rankings?
Write as connected prose, 50-60 words max.}

DOMAIN AUTHORITY [Badge]
{Problem-Cause-Consequence format: Where does {Brand} stand against competitors?
Why is this the case? What does this limit in terms of ranking potential?
Write as connected prose, 50-60 words max.}
```

**Example (General Overview):**
> "{Brand}'s website attracts visitors who already know the brand, but struggles to capture new audiences actively searching for solutions. This over-reliance on direct traffic stems from limited organic search visibility, meaning potential customers are finding competitors instead—leaving significant revenue on the table."

---

### SLIDE 7: Organic Traffic Analysis
**Focus:** Traffic composition and geographic distribution

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 7: ORGANIC TRAFFIC ANALYSIS
Slide Label: Organic Traffic Analysis
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title that frames the story — e.g., "Search Traffic Carries Hidden Risk"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about traffic source balance or geographic opportunity — explain the condition and its business meaning}

OBSERVATION (30 words max):
{Business implication and directional guidance — what this means for strategy}

---

CHART DATA:
• Traffic Sources (Pie): Organic %, Direct %, Paid %, Social %, Referral %
• Top Countries (Bar): Country 1 %, Country 2 %, Country 3 %, Country 4 %, Others %
• Keyword Position (Column): Pos 1-3 %, Pos 4-10 %, Pos 11-20 %, Pos 21+ %
```

**Insight Guidance:**
- If organic < 40%: Highlight over-reliance on other channels
- If one country > 70%: Highlight geographic concentration risk
- If Pos 21+ > 50%: Highlight ranking invisibility

---

### SLIDE 8: Organic Search Analysis (GSC)
**Focus:** Search visibility and click efficiency

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 8: ORGANIC SEARCH ANALYSIS
Slide Label: Google Search Analysis
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Visibility Without Engagement"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about impressions-to-clicks efficiency or ranking position — explain what the performance trend reveals}

OBSERVATION (30 words max):
{Business implication — what needs to change and why it matters}

---

METRICS:
• Total Impressions: {number} | Change: {+/-X%}
• Site CTR: {X.XX%} | Change: {+/-X%}
• Total Clicks: {number} | Change: {+/-X%}
• Average Position: {X.X} | Change: {+/-X%}

CHARTS:
• CTR Trend (Line): {describe trend}
• Average Position Trend (Line): {describe trend}
```

**Insight Guidance:**
- CTR < 2%: Focus on listing optimization opportunity
- Impressions up but clicks down: Highlight the visibility-engagement gap
- Position > 20: Emphasize the "page 2+ invisibility" problem

---

### SLIDE 9: Competitive Benchmarking
**Focus:** Market position relative to competitors

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 9: COMPETITIVE BENCHMARKING
Slide Label: Competitive Benchmarking
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Behind Market Leaders"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about competitive gap — explain where {Brand} stands and what it means for market position}

OBSERVATION (30 words max):
{Business implication — what this competitive reality means for growth strategy}

---

COMPARISON TABLE:
| Metrics | {Brand} | {Comp 1} | {Comp 2} | {Comp 3} | {Comp 4} | {Comp 5} |
|---------|---------|----------|----------|----------|----------|----------|
| Domain Rating | | | | | | |
| Monthly Traffic | | | | | | |
| Total Keywords | | | | | | |
| Page 1 Keywords | | | | | | |
| Referring Domains | | | | | | |
```

**Insight Guidance:**
- If lowest authority: Frame as "emerging player" challenge
- If mid-pack: Identify the specific metrics preventing leadership
- If traffic leader but authority laggard: Highlight vulnerability

---

### SLIDE 10: User Engagement
**Focus:** Engagement quality comparison between periods

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 10: USER ENGAGEMENT
Slide Label: User Engagement
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Content Resonance Declining"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about engagement trend — explain what the pattern reveals about content effectiveness}

OBSERVATION (30 words max):
{Business implication — what this means for content strategy and user experience}

---

ENGAGEMENT COMPARISON TABLE:
| Period | Channel | Engagement Rate | Engaged Sessions |
|--------|---------|-----------------|------------------|
| {Start Date} - {End Date} (Previous 6 Months) | Organic Search | {XX.XX%} | {number} |
| {Start Date} - {End Date} (Last 6 Months) | Organic Search | {XX.XX%} | {number} |

CHANGE INDICATORS:
• Engagement Rate: {+/-X.XX%} {▲/▼}
• Engaged Sessions: {+/-X%} {▲/▼}

AVG ENGAGEMENT TIME:
• Previous 6 Months: {Xm XXs}
• Last 6 Months: {Xm XXs}
```

**Insight Guidance:**
- Declining engagement: Focus on content-intent mismatch
- Stable but low: Highlight optimization opportunity
- Improving: Acknowledge progress while identifying next level

---

### SLIDE 11: Site Health
**Focus:** Overall site health visual assessment

**⚠️ IMPORTANT: This slide uses a SEMrush Site Health screenshot ONLY. No tables of individual issues.**

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 11: SITE HEALTH
Slide Label: Site Health
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Technical Foundation Needs Attention"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about overall site health — explain what the health score reveals about crawl efficiency and technical stability}

OBSERVATION (30 words max):
{Business implication — what site health issues mean for indexing and search visibility}

---

VISUAL ELEMENT:
[PASTE SEMRUSH SITE HEALTH SCREENSHOT HERE]
Screenshot should show: Health Score %, Pages Crawled, Total Issues breakdown

INTERPRETATION (Quick overview, 40-50 words):
{General assessment of the site's technical foundation. Summarize what the screenshot reveals about the overall health status, the scale of issues, and the primary categories of concern. Do NOT list individual issues here.}
```

**Insight Guidance:**
- Health < 70%: Position as urgent technical remediation
- Health 70-85%: Focus on optimization opportunity
- Health > 85%: Acknowledge strength, identify refinements

**Visual Reference:**
- The screenshot should display the SEMrush Site Audit overview showing the health score gauge, pages crawled count, and issue category breakdown
- Do NOT create tables listing individual critical/high priority issues—those belong in Slide 19 (Technical Issues Overview)

---

### SLIDE 12: Summary — Where {Brand} Stands Today
**Focus:** Consolidate insights from Slides 7-11

**Structure: 3 Boxes representing the key areas discussed**

Each box represents one major area from the "Where You Stand" section. Each box contains ONLY issues and actions—no impacts.

| Box | Area | Content |
|-----|------|---------|
| **Box 1** | Traffic Acquisition | Issues + Actions from Slides 7-8 |
| **Box 2** | Market Position | Issues + Actions from Slide 9-10 |
| **Box 3** | Technical Foundation | Issues + Actions from Slide 11 |

**Issue Sentence Formula:** `[What's happening] + [Why it's happening]`
**Action Sentence Formula:** `[Solution approach] + [Expected outcome]`

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 12: SUMMARY — WHERE {BRAND} STANDS TODAY
Slide Label: Summary
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Summary title — e.g., "Current Position Assessment"}

PRIORITY: {C/H/M/L}

KEY HIGHLIGHT (30 words max):
{Single most important finding from the organic traffic section — the one thing leadership must understand}

OBSERVATION (30 words max):
{Business implication and strategic direction}

---

BOX 1 — TRAFFIC ACQUISITION
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}

BOX 2 — MARKET POSITION
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}

BOX 3 — TECHNICAL FOUNDATION
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
```

**Example Issues (Concrete, What + Why):**
```
❌ WRONG (Judgment only):
• Over-reliance on direct traffic limits new customer acquisition
• Most keywords rank on page 2 or beyond
• Organic search contributes below industry benchmark

✅ CORRECT (What + Why):
• New audience acquisition is stalled because 78% of traffic comes from people who already know {Brand}
• Search listings get ignored because most keywords rank on page 5+ where no one scrolls
• Organic contributes only 22% of traffic because {Brand} lacks content for non-branded searches
```

**Example Actions (Solution + Outcome):**
```
❌ WRONG (Vague):
• Develop non-branded keyword strategy
• Prioritize moving page 2 keywords to page 1
• Create content targeting high-intent queries

✅ CORRECT (Solution + Outcome):
• Build content targeting "how to" and comparison queries to capture users before they know {Brand}
• Optimize page 2 keywords with internal linking and content refresh to push them into clickable positions
• Create service-specific landing pages to rank for transactional searches driving qualified leads
```

---

### SLIDE 14: Meta Tags & Headings
**Focus:** On-page optimization issues

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 14: META TAGS & HEADINGS
Slide Label: Meta Tags & Headings
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "On-Page Elements Underperforming"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about meta tag and heading optimization — explain what these issues reveal about content structure}

OBSERVATION (30 words max):
{Business implication — what poor on-page SEO means for rankings and click-through}

---

ISSUES TABLE (Left):
| Issue Name | Issue Count |
|------------|-------------|
| {Issue} | {count} |

ISSUES TABLE (Right):
| Issue Name | Issue Count |
|------------|-------------|
| {Issue} | {count} |
```

---

### SLIDE 15: Keyword Gap & Content Opportunity
**Focus:** Content gaps versus competitors with specific competitive positioning

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 15: KEYWORD GAP & CONTENT OPPORTUNITY
Slide Label: Keyword Gap Analysis
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Search Demand Left Uncaptured"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about keyword gaps — explain what these missing keywords represent in terms of business opportunity}

OBSERVATION (30 words max):
{Business implication — what content gaps mean for competitive positioning and growth}

---

KEYWORD GAP TABLE (Competitive Position Comparison):
| Keyword | Competitor 1 | Competitor 2 | Competitor 3 | {Brand} Position |
|---------|--------------|--------------|--------------|------------------|
| {keyword} | #{rank} | #{rank} | #{rank} | Not ranking / #{rank} |
| {keyword} | #{rank} | #{rank} | #{rank} | Not ranking / #{rank} |
| {keyword} | #{rank} | #{rank} | #{rank} | Not ranking / #{rank} |
| {keyword} | #{rank} | #{rank} | #{rank} | Not ranking / #{rank} |
| {keyword} | #{rank} | #{rank} | #{rank} | Not ranking / #{rank} |

KEYWORD OPPORTUNITY BY INTENT (Pie Chart + Table):
| Keyword Category | Sample Keywords | Total Volume | % of Total |
|-----------------|-----------------|--------------|------------|
| Informational | "{example 1}", "{example 2}" | {volume} | {%} |
| Commercial | "{example 1}", "{example 2}" | {volume} | {%} |
| Transactional | "{example 1}", "{example 2}" | {volume} | {%} |
| Navigational | "{example 1}", "{example 2}" | {volume} | {%} |
```

**Insight Guidance:**
- Focus on high-volume keywords where competitors rank but {Brand} doesn't
- Highlight the intent mix to show content strategy opportunities
- Emphasize the gap as "traffic going to competitors by default"

---

### SLIDE 16: Summary — Content Visibility Gaps
**Focus:** Consolidate insights from Slides 14-15

**Structure: 2 Boxes representing the key content areas discussed**

| Box | Area | Content |
|-----|------|---------|
| **Box 1** | On-Page Optimization | Issues + Actions from Slide 14 |
| **Box 2** | Keyword Coverage | Issues + Actions from Slide 15 |

**Issue Sentence Formula:** `[What's happening] + [Why it's happening]`
**Action Sentence Formula:** `[Solution approach] + [Expected outcome]`

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 16: SUMMARY — CONTENT VISIBILITY GAPS & INSIGHTS
Slide Label: Summary
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Summary title — e.g., "Content Strategy Gaps Identified"}

PRIORITY: {C/H/M/L}

KEY HIGHLIGHT (30 words max):
{Single most important content finding — the strategic content challenge}

OBSERVATION (30 words max):
{Business implication and strategic direction}

---

BOX 1 — ON-PAGE OPTIMIZATION
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}

BOX 2 — KEYWORD COVERAGE
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
```

**Example Issues (Concrete, What + Why):**
```
❌ WRONG:
• Meta tag issues affecting click-through
• Keyword gaps exist versus competitors
• Content structure needs improvement

✅ CORRECT:
• Pages get skipped in search results because 340 URLs have duplicate or missing meta descriptions
• Competitors capture 45,000 monthly searches because {Brand} has no content for informational queries
• Search engines can't understand page topics because 28% of pages lack proper H1 hierarchy
```

**Example Actions (Solution + Outcome):**
```
❌ WRONG:
• Fix meta tag issues
• Create content for keyword gaps
• Improve heading structure

✅ CORRECT:
• Rewrite meta descriptions for top 50 traffic pages to differentiate listings and improve CTR
• Publish 10 informational articles targeting high-volume gaps to capture top-of-funnel searches
• Implement H1-H2-H3 template across service pages to clarify content structure for crawlers
```

---

### SLIDE 18: Crawlability Analysis (Conditional)
**Generate only if GSC/crawl screenshot provided**

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 18: CRAWLABILITY ANALYSIS
Slide Label: Crawlability Analysis
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Indexing Signals Need Attention"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about crawl/index status — explain what the indexed vs not-indexed ratio reveals}

OBSERVATION (30 words max):
{Business implication — what crawl issues mean for organic visibility}

---

VISUAL ELEMENT:
[PASTE GSC PAGE INDEXING SCREENSHOT HERE]

INDEX STATUS:
• Not Indexed: {number} ({X} reasons)
• Indexed: {number}

REASONS FOR NON-INDEXING (from screenshot):
{List key reasons with page counts}
```

---

### SLIDE 19: Technical Issues Overview
**Focus:** Detailed technical issue breakdown

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 19: TECHNICAL SEO ISSUES OVERVIEW
Slide Label: Technical Issues Overview
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Technical Barriers to Growth"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about technical landscape — explain what these issues collectively reveal}

OBSERVATION (30 words max):
{Business implication — what to tackle first and why}

---

ISSUES TABLE (Left - Higher Priority):
| Issue Name | Issue Count |
|------------|-------------|
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |

ISSUES TABLE (Right - Medium Priority):
| Issue Name | Issue Count |
|------------|-------------|
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
| {Issue} | {count} |
```

---

### SLIDE 20: Schema Markup (Conditional)
**Generate only if Rich Results Test screenshot provided**

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 20: SCHEMA MARKUP
Slide Label: Schema Markup
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Structured Data Opportunities"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about schema implementation — explain what the current state means for rich results}

OBSERVATION (30 words max):
{Business implication — what schema improvements could deliver}

---

VISUAL ELEMENT:
[PASTE RICH RESULTS TEST SCREENSHOT HERE]

SCHEMA STATUS:
{Interpretation of detected schemas, errors, and opportunities}
```

---

### SLIDE 21: PageSpeed Insights (Conditional)
**Generate only if PageSpeed screenshot provided**

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 21: PAGESPEED INSIGHTS
Slide Label: PageSpeed Insights
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Speed Affecting User Experience"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about page speed — explain what the scores reveal about user experience}

OBSERVATION (30 words max):
{Business implication — what speed improvements would achieve}

---

VISUAL ELEMENT:
[PASTE PAGESPEED INSIGHTS SCREENSHOT HERE]

PERFORMANCE SUMMARY:
• Mobile Score: {score}
• Desktop Score: {score}
• Core Web Vitals: {status}
```

---

### SLIDE 22: Summary — Technical SEO
**Focus:** Consolidate insights from Slides 18-21

**Structure: 3 Boxes representing the key technical areas discussed**

| Box | Area | Content |
|-----|------|---------|
| **Box 1** | Crawl & Indexing | Issues + Actions from Slides 18-19 |
| **Box 2** | Structured Data | Issues + Actions from Slide 20 |
| **Box 3** | Page Performance | Issues + Actions from Slide 21 |

**Issue Sentence Formula:** `[What's happening] + [Why it's happening]`
**Action Sentence Formula:** `[Solution approach] + [Expected outcome]`

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 22: SUMMARY — TECHNICAL SEO
Slide Label: Summary
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Summary title — e.g., "Technical Foundation Assessment"}

PRIORITY: {C/H/M/L}

KEY HIGHLIGHT (30 words max):
{Single most important technical finding — the main barrier}

OBSERVATION (30 words max):
{Business implication and strategic direction}

---

BOX 1 — CRAWL & INDEXING
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}

BOX 2 — STRUCTURED DATA
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}

BOX 3 — PAGE PERFORMANCE
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
```

**Example Issues (Concrete, What + Why):**
```
❌ WRONG:
• Crawl budget being wasted
• Schema markup has errors
• Page speed needs improvement

✅ CORRECT:
• Google wastes crawl budget on 23,000 redirect pages because old URLs weren't properly consolidated
• Product pages miss rich snippet eligibility because review schema has validation errors
• Mobile users abandon pages because LCP takes 5.1 seconds due to unoptimized hero images
```

**Example Actions (Solution + Outcome):**
```
❌ WRONG:
• Fix redirect chains
• Implement proper schema
• Improve page speed

✅ CORRECT:
• Consolidate redirect chains into direct 301s to recover link equity flowing to key pages
• Fix review schema validation errors to enable star ratings in search results
• Compress and lazy-load hero images to bring LCP under 2.5s and reduce bounce rate
```

**Note:** If conditional slides (18, 20, 21) are not available, adjust boxes to cover available data only.

---

### SLIDE 24: Domain Authority
**Focus:** Authority metrics and competitive position

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 24: DOMAIN AUTHORITY
Slide Label: Domain Authority
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Sharp, engaging title — e.g., "Trust Signals Behind Competitors"}

PRIORITY: {C/H/M/L}

KEY MESSAGE (30 words max):
{One strategic insight about authority position — explain what the authority gap means for competitive rankings}

OBSERVATION (30 words max):
{Business implication — what building authority requires and why it matters}

---

AUTHORITY METRICS DISPLAY:
• Ahrefs Domain Rating: {score}
• Ahrefs URL Rating: {score}
• Ahrefs Referring Domains: {count}
• SEMrush Authority Score: {score}
• SEMrush Toxicity Score: {level}
• SEMrush Referring Domains: {count}

TOXICITY BREAKDOWN:
• Toxic: {%} ({count})
• Potential Toxic: {%} ({count})
• Non-Toxic: {%} ({count})
```

---

### SLIDE 25: Summary — Domain Authority
**Focus:** Consolidate insights from Slide 24

**Structure: 2 Boxes representing authority areas**

| Box | Area | Content |
|-----|------|---------|
| **Box 1** | Authority Position | Issues + Actions |
| **Box 2** | Link Profile Health | Issues + Actions |

**Issue Sentence Formula:** `[What's happening] + [Why it's happening]`
**Action Sentence Formula:** `[Solution approach] + [Expected outcome]`

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 25: SUMMARY — DOMAIN AUTHORITY
Slide Label: Summary
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Summary title — e.g., "Authority Building Required"}

PRIORITY: {C/H/M/L}

KEY HIGHLIGHT (30 words max):
{Single most important authority finding — the competitive constraint}

OBSERVATION (30 words max):
{Business implication and strategic direction}

---

BOX 1 — AUTHORITY POSITION
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}

BOX 2 — LINK PROFILE HEALTH
Issues:
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}
• {What's happening} because {why it's happening}

Actions:
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
• {Solution approach} to {expected outcome}
```

**Example Issues (Concrete, What + Why):**
```
❌ WRONG:
• Domain authority is below competitors
• Limited referring domains
• Toxic backlinks present in profile

✅ CORRECT:
• {Brand} loses head-to-head rankings because DR 42 can't compete with competitor average of 58
• Link building momentum stalled because only 12 new referring domains acquired in 6 months
• 321 toxic links from spam directories are dragging down trust signals with Google
```

**Example Actions (Solution + Outcome):**
```
❌ WRONG:
• Build more backlinks
• Pursue guest posting opportunities
• Disavow toxic links

✅ CORRECT:
• Secure 5 editorial links monthly from industry publications to close the authority gap within 12 months
• Launch digital PR campaign around original research to earn natural links from news sites
• Submit disavow file for 321 toxic domains to restore trust signals before next algorithm update
```

---

### SLIDE 27: SEO Audit Findings Summary
**Focus:** Consolidated view across all three pillars

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 27: SEO AUDIT FINDINGS SUMMARY
Slide Label: SEO Audit Findings Summary
╚══════════════════════════════════════════════════════════════════╝

TITLE (4-7 words): 
{Summary headline — e.g., "Priority Actions for Growth"}

SUBTITLE:
{One sentence describing the dominant theme across findings}

---

COLUMN 1 — TECHNICAL SEO [Badge]

Issues:
• {Key technical issue 1}
• {Key technical issue 2}
• {Key technical issue 3}

Next Actions:
• {Specific technical action 1}
• {Specific technical action 2}
• {Specific technical action 3}

COLUMN 2 — CONTENT SEO [Badge]

Issues:
• {Key content issue 1}
• {Key content issue 2}
• {Key content issue 3}

Next Actions:
• {Specific content action 1}
• {Specific content action 2}
• {Specific content action 3}

COLUMN 3 — DOMAIN AUTHORITY [Badge]

Issues:
• {Key authority issue 1}
• {Key authority issue 2}
• {Key authority issue 3}

Next Actions:
• {Specific authority action 1}
• {Specific authority action 2}
• {Specific authority action 3}
```

---

### SLIDE 28: KPI & Benchmark
**Focus:** Target setting and measurement framework

```
TEMPLATE:
╔══════════════════════════════════════════════════════════════════╗
SLIDE 28: KPI & BENCHMARK
Slide Label: KPI & Benchmark
╚══════════════════════════════════════════════════════════════════╝

EXPECTED RESULT FROM SEO HYGIENE EXERCISE

| Metric | Current | Target | Benchmark |
|--------|---------|--------|-----------|
| Organic Traffic CTR | {current}% | +1% Improvement | CTR 3-5% (Industry average) |
| Ranking Page Position | {current} | 10-50% Target position improvement | — |
| Organic Traffic | {current sessions} | +15% Improvement on SERPs | — |

---

DISCLAIMER:
Expected Results are based on estimated data. We will reassess the Estimated Results when we get access to Google Analytics 4 and Google Search Console. Construct Digital will work towards the target but actual results may vary due to multiple factors outside our control.
```

---

## SEO Service Recommendation (For Slide 27 Context)

Based on audit findings, recommend ONE primary focus:

### OPTION A: Technical SEO Hygiene
**Recommend when:** Site Health < 75%, Critical Errors > 1,000, or Indexing Issues > 30%

### OPTION B: Content Building
**Recommend when:** Keyword Gaps > 500, Content thin, or CTR dropping with good technical health

### OPTION C: Off-Page / Link Building
**Recommend when:** Authority Score < Competitor Average by 20+ points and technical/content foundations are solid

**Decision Logic:**
```
IF Site Health < 75% OR Critical Errors > 1,000 OR Indexing Issues > 30%:
    → Recommend TECHNICAL SEO HYGIENE
    
ELSE IF Keyword Gaps > 500 OR Content thin OR CTR dropping:
    → Recommend CONTENT BUILDING
    
ELSE IF Authority Score < Competitor Average by 20+ points:
    → Recommend OFF-PAGE / LINK BUILDING
    
DEFAULT (when multiple areas need work):
    → Start with TECHNICAL if any critical issues exist
    → Then CONTENT if content gaps are larger than authority gaps
    → Then OFF-PAGE if authority is the primary limiting factor
```

---

## Data Flow

```
Slide 7  (Organic Traffic)    ───┐
Slide 8  (GSC Analysis)       ───┤
Slide 9  (Competitive)        ───┼──→ Slide 12 Summary ──→ Slide 5 (General)
Slide 10 (Engagement)         ───┤
Slide 11 (Site Health)        ───┘

Slide 14 (Meta Tags)          ───┐
Slide 15 (Keyword Gap)        ───┴──→ Slide 16 Summary ──→ Slide 5 (Content)

Slide 18 (Crawlability)*      ───┐
Slide 19 (Technical Issues)   ───┼──→ Slide 22 Summary ──→ Slide 5 (Technical)
Slide 20 (Schema)*            ───┤
Slide 21 (PageSpeed)*         ───┘

Slide 24 (Domain Authority)   ──────→ Slide 25 Summary ──→ Slide 5 (Authority)

All Summaries ─────────────────────────────────────────→ Slide 27 (Findings)
                                                       → Slide 28 (KPIs)

* = Conditional (requires user screenshot)
⚠️ Generate Slide 5 LAST
```

---

## Workflow

### Step 1: Context Gathering

Request the following inputs:

**Required:**
- Client logo file (PNG/SVG) — to be placed in `brand guidelines/`
- Data files (GA4, GSC, Ahrefs, SEMrush exports)

**Optional:**
- Crawlability screenshot (GSC Index Coverage)
- Rich Results Test screenshot
- PageSpeed Insights screenshot

### Step 2: Load Brand Configuration

Reference `brand guidelines/brand-config.json` to load:
- Brand name and website URL
- Audit period dates
- Competitor list
- Contact information

Use `CD-Logo-Light.png` for dark backgrounds (cover slide, section dividers).
Use `CD-Logo-Dark.png` for light backgrounds (internal slides).

### Step 3: Data Extraction

Extract metrics from uploaded files using **DATA_SCHEMAS.md**.

### Step 4: Generate Insights

Generate slide-by-slide content using **INSIGHT_ENGINE.md**.

**Generation Order:**
```
Round 1: Data slides (7, 8, 9, 10, 11, 14, 15, 19, 24)
Round 2: Conditional slides (18, 20, 21) — if screenshots provided
Round 3: Section summaries (12, 16, 22, 25)
Round 4: Consolidation (27, 28)
Round 5: Executive summary (5) — LAST
```

---

## Writing Rules

### The Golden Rule
**INTERPRET, don't report. One problem per slide. One clear insight.**

### The Formula
**Key Message = What's happening + Why it matters (30 words)**

### Voice Examples

| ❌ Data Dumping | ✅ Strategic Interpretation |
|-----------------|----------------------------|
| "CTR is 0.24%, below 2-3% benchmark" | "{Brand} ranks where searchers don't look—position 52 means appearing on page 6, invisible to 99% of potential visitors" |
| "Authority score 22 vs competitor avg 34" | "Competitors have built stronger trust signals over time, making it harder for {Brand} to outrank them for the same keywords" |
| "1,472 keyword gaps identified" | "Every month, thousands of relevant searches go to competitors because {Brand} has no content to capture them" |
| "Engagement rate dropped 2.8%" | "Visitors are finding less value in {Brand}'s content—engagement has declined for 6 consecutive months" |

### What NOT to Write

❌ "The data shows that..."
❌ "According to our analysis..."
❌ "It is recommended that..."
❌ "The following issues were identified..."
❌ Repeating numbers that are already in the table

### What TO Write

✅ Start with the insight, not the data
✅ Explain cause and effect
✅ Connect to business outcomes
✅ Use active voice
✅ Name the problem directly

---

## Priority Badges

| Badge | When to Use |
|-------|-------------|
| **C** (Critical) | Blocking growth now. Immediate action required. |
| **H** (High) | Significant impact. Address this quarter. |
| **M** (Medium) | Optimization opportunity. |
| **L** (Low) | Minor improvement. |

See **INTERPRETATION_FRAMEWORK.md** for specific thresholds.

---

## Quality Checklist

Before delivering:

- [ ] Brand config loaded from `brand guidelines/brand-config.json`
- [ ] Correct CD logo used (Light for dark backgrounds, Dark for light backgrounds)
- [ ] Every slide has a Slide Label under the title
- [ ] Every Title is 4-7 words, sharp and engaging
- [ ] Every Key Message ≤ 30 words
- [ ] Every Observation ≤ 30 words
- [ ] Summary boxes contain Issues + Actions only (no Impacts)
- [ ] One problem per slide — no multiple issues
- [ ] Insights interpret data, don't repeat it
- [ ] Uses {Brand} name, never "you/your"
- [ ] No jargon without explanation
- [ ] Clear cause → effect → action flow
- [ ] Slide 5 generated LAST from summaries only
- [ ] Slide 5 uses problem-cause-consequence format, NO data points
- [ ] Slide 11 uses screenshot only, no issue tables
- [ ] Slide 15 uses new keyword gap table format with competitive positions
- [ ] All tables have actual data, no placeholders
