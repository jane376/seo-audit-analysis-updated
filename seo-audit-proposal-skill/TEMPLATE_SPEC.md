# Template Specification

> **Slide structure and visual elements.**
> For writing voice, see `INSIGHT_ENGINE.md`
> For data extraction, see `DATA_SCHEMAS.md`
> For benchmarks, see `INTERPRETATION_FRAMEWORK.md`

---

## Slide Structure Overview

| # | Slide Name | Type | Slide Label | Generates |
|---|------------|------|-------------|-----------|
| 1 | Cover | Static | — | — |
| 2 | SEO Audit Overview | Static | — | — |
| 3 | Planning Phase | Static | — | — |
| 4 | Index | Static | — | — |
| **5** | **Executive Summary** | **Analysis** | **Executive Summary** | **LAST** |
| 6 | Divider | Static | — | — |
| **7** | **Organic Traffic** | **Data** | **Organic Traffic Analysis** | Key message + Observation + Charts |
| **8** | **GSC Analysis** | **Data** | **Google Search Analysis** | Key message + Observation + Metrics |
| **9** | **Competitive** | **Data** | **Competitive Benchmarking** | Key message + Observation + Table |
| **10** | **Engagement** | **Data** | **User Engagement** | Key message + Observation + Metrics |
| **11** | **Site Health** | **Data** | **Site Health** | Key message + Observation + Screenshot |
| **12** | **Summary: Where You Stand** | **Summary** | **Summary** | Key highlight + 3 Boxes (Issues + Actions) |
| 13 | Divider | Static | — | — |
| **14** | **Meta Tags** | **Data** | **Meta Tags & Headings** | Key message + Observation + Tables |
| **15** | **Keyword Gap** | **Data** | **Keyword Gap Analysis** | Key message + Observation + Tables |
| **16** | **Summary: Content** | **Summary** | **Summary** | Key highlight + 2 Boxes (Issues + Actions) |
| 17 | Divider | Static | — | — |
| **18** | **Crawlability** | **Conditional** | **Crawlability Analysis** | If screenshot provided |
| **19** | **Technical Issues** | **Data** | **Technical Issues Overview** | Key message + Observation + Tables |
| **20** | **Schema** | **Conditional** | **Schema Markup** | If screenshot provided |
| **21** | **PageSpeed** | **Conditional** | **PageSpeed Insights** | If screenshot provided |
| **22** | **Summary: Technical** | **Summary** | **Summary** | Key highlight + 3 Boxes (Issues + Actions) |
| 23 | Divider | Static | — | — |
| **24** | **Domain Authority** | **Data** | **Domain Authority** | Key message + Observation + Metrics |
| **25** | **Summary: Authority** | **Summary** | **Summary** | Key highlight + 2 Boxes (Issues + Actions) |
| 26 | Divider | Static | — | — |
| **27** | **Findings Summary** | **Consolidation** | **SEO Audit Findings Summary** | 3-column matrix |
| **28** | **KPI & Benchmark** | **Targets** | **KPI & Benchmark** | Table + Disclaimer |
| 29 | Thank You | Static | — | — |

---

## Slide Label Placement

Every analysis slide MUST include a **Slide Label** positioned directly under the main title. This provides consistent navigation and identifies the slide type.

**Visual Format:**
```
┌─────────────────────────────────────────────────────┐
│                                          [Badge]    │
│                                                     │
│              {Title - 4-7 words}                    │
│              ─────────────────                      │
│              Slide Label                            │
│                                                     │
│              {Observation}                          │
│                                                     │
│     ┌─────────────────────────────────────────┐    │
│     │                                         │    │
│     │          [Visual Elements]              │    │
│     │                                         │    │
│     └─────────────────────────────────────────┘    │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## Data Flow

```
Slide 7  ──┐
Slide 8  ──┼──→ Slide 12 ──→ Slide 5 (General)
Slide 9  ──┤
Slide 10 ──┤
Slide 11 ──┘

Slide 14 ──┼──→ Slide 16 ──→ Slide 5 (Content)
Slide 15 ──┘

Slide 18* ──┐
Slide 19  ──┼──→ Slide 22 ──→ Slide 5 (Technical)
Slide 20* ──┤
Slide 21* ──┘

Slide 24 ──────→ Slide 25 ──→ Slide 5 (Authority)

All Summaries ──→ Slide 27, 28

* = Conditional
⚠️ Slide 5 LAST
```

---

## Visual Elements by Slide

### SLIDE 5: Executive Summary (Path to Digital Visibility)
**Slide Label: Executive Summary**

| Element | Type | Content |
|---------|------|---------|
| Box 1 | General Overview | Problem → Cause → Consequence (NO data points) |
| Box 2 | Content SEO | Problem → Cause → Consequence (NO data points) |
| Box 3 | Technical SEO | Problem → Cause → Consequence (NO data points) |
| Box 4 | Domain Authority | Problem → Cause → Consequence (NO data points) |

**⚠️ NO percentages, NO specific numbers. Interpretation only.**

---

### SLIDE 7: Organic Traffic
**Slide Label: Organic Traffic Analysis**

| Element | Type | Data |
|---------|------|------|
| Chart 1 | Pie | Traffic sources (Organic %, Direct %, Referral %, Social %) |
| Chart 2 | Horizontal Bar | Top 5 countries by sessions |
| Chart 3 | Column | Position distribution (Rank 1-3, 4-10, 11-20, 21+) |

---

### SLIDE 8: GSC Analysis
**Slide Label: Google Search Analysis**

| Element | Type | Data |
|---------|------|------|
| Metric 1 | Large Number | Total Impressions |
| Metric 2 | Large Number | Site CTR (%) |
| Metric 3 | Large Number | Total Clicks |
| Metric 4 | Large Number | Avg Position |
| Chart 1 | Line | CTR Trend |
| Chart 2 | Line | Average Position Trend |

---

### SLIDE 9: Competitive Benchmarking
**Slide Label: Competitive Benchmarking**

| Element | Type | Data |
|---------|------|------|
| Table | Comparison | Domain, Authority, Traffic, Keywords, Page 1 Keywords, Ref Domains |

**Table Structure:**
| Metrics | {Brand} | {Comp 1} | {Comp 2} | {Comp 3} | {Comp 4} | {Comp 5} |
|---------|---------|----------|----------|----------|----------|----------|
| Domain Rating | | | | | | |
| Monthly Traffic | | | | | | |
| Total Keywords | | | | | | |
| Page 1 Keywords | | | | | | |
| Referring Domains | | | | | | |

---

### SLIDE 10: User Engagement
**Slide Label: User Engagement**

| Element | Type | Data |
|---------|------|------|
| Chart | Line | Engagement trend (Previous 6 months vs Current 6 months) |
| Table | Comparison | Period, Channel, Engagement Rate, Engaged Sessions |
| Metric | Text | Avg Engagement Time (Previous vs Current) |

---

### SLIDE 11: Site Health
**Slide Label: Site Health**

**⚠️ SCREENSHOT ONLY — No issue tables**

| Element | Type | Data |
|---------|------|------|
| Screenshot | Image | SEMrush Site Health overview (Health Score gauge, Pages Crawled, Issues breakdown) |
| Interpretation | Text | 40-50 word general assessment |

**DO NOT include:**
- Critical Issues table
- High Priority table
- Individual issue listings

**The screenshot should display:**
- Health Score percentage gauge
- Pages Crawled count
- Total Issues count
- Issue category breakdown visualization

---

### SLIDE 12: Summary — Where You Stand
**Slide Label: Summary**

**Structure: 3 Boxes with Issues + Actions only**

| Element | Type | Content |
|---------|------|---------|
| Key Highlight | Text | Single most important finding (15-30 words) |
| Observation | Text | Business implication and direction (30 words max) |
| Box 1 | Traffic Acquisition | Issues (3 bullets) + Actions (3 bullets) |
| Box 2 | Market Position | Issues (3 bullets) + Actions (3 bullets) |
| Box 3 | Technical Foundation | Issues (3 bullets) + Actions (3 bullets) |

**Box Titles (Reframed):**
- Box 1: "Traffic Acquisition" (from Slides 7-8)
- Box 2: "Market Position" (from Slides 9-10)
- Box 3: "Technical Foundation" (from Slide 11)

---

### SLIDE 14: Meta Tags & Headings
**Slide Label: Meta Tags & Headings**

| Element | Type | Data |
|---------|------|------|
| Table 1 | Issues (Left) | Issue Name, Issue Count |
| Table 2 | Issues (Right) | Issue Name, Issue Count |

---

### SLIDE 15: Keyword Gap
**Slide Label: Keyword Gap Analysis**

**NEW TABLE STRUCTURE:**

| Element | Type | Data |
|---------|------|------|
| Table 1 | Competitive Position | Keyword, Competitor 1 Position, Competitor 2 Position, Competitor 3 Position, {Brand} Position |
| Chart | Pie | Keyword Distribution by Intent |
| Table 2 | Opportunity by Intent | Keyword Category, Sample Keywords, Total Volume, % of Total |

**Keyword Gap Table Structure:**
| Keyword | {Comp 1} | {Comp 2} | {Comp 3} | {Brand} Position |
|---------|----------|----------|----------|------------------|
| {keyword} | #{rank} | #{rank} | #{rank} | Not ranking / #{rank} |

**Opportunity by Intent Table Structure:**
| Keyword Category | Sample Keywords | Total Volume | % of Total |
|-----------------|-----------------|--------------|------------|
| Informational | "{example}", "{example}" | {volume} | {%} |
| Commercial | "{example}", "{example}" | {volume} | {%} |
| Transactional | "{example}", "{example}" | {volume} | {%} |
| Navigational | "{example}", "{example}" | {volume} | {%} |

---

### SLIDE 16: Summary — Content
**Slide Label: Summary**

**Structure: 2 Boxes with Issues + Actions only**

| Element | Type | Content |
|---------|------|---------|
| Key Highlight | Text | Single most important content finding (15-30 words) |
| Observation | Text | Business implication and direction (30 words max) |
| Box 1 | On-Page Optimization | Issues (3 bullets) + Actions (3 bullets) |
| Box 2 | Keyword Coverage | Issues (3 bullets) + Actions (3 bullets) |

---

### SLIDE 18: Crawlability (Conditional)
**Slide Label: Crawlability Analysis**

| Element | Type | Data |
|---------|------|------|
| Screenshot | Image | GSC Page Indexing screenshot |
| Status | Numbers | Not Indexed count, Indexed count |
| Table | Reasons | Blocking reasons with page counts |

---

### SLIDE 19: Technical Issues
**Slide Label: Technical Issues Overview**

| Element | Type | Data |
|---------|------|------|
| Table 1 | Issues (Left) | Higher Priority - Issue Name, Issue Count |
| Table 2 | Issues (Right) | Medium Priority - Issue Name, Issue Count |

---

### SLIDE 20: Schema (Conditional)
**Slide Label: Schema Markup**

| Element | Type | Data |
|---------|------|------|
| Screenshot | Image | Rich Results Test screenshot |
| Interpretation | Text | Schema status assessment |

---

### SLIDE 21: PageSpeed (Conditional)
**Slide Label: PageSpeed Insights**

| Element | Type | Data |
|---------|------|------|
| Screenshot | Image | PageSpeed Insights screenshot (Mobile + Desktop) |
| Score | Large Number | Mobile Score |
| Score | Large Number | Desktop Score |
| Metrics | CWV | LCP, TBT/INP, CLS |

---

### SLIDE 22: Summary — Technical
**Slide Label: Summary**

**Structure: 3 Boxes with Issues + Actions only**

| Element | Type | Content |
|---------|------|---------|
| Key Highlight | Text | Single most important technical finding (15-30 words) |
| Observation | Text | Business implication and direction (30 words max) |
| Box 1 | Crawl & Indexing | Issues (3 bullets) + Actions (3 bullets) |
| Box 2 | Structured Data | Issues (3 bullets) + Actions (3 bullets) |
| Box 3 | Page Performance | Issues (3 bullets) + Actions (3 bullets) |

**Note:** Adjust boxes based on available conditional slides.

---

### SLIDE 24: Domain Authority
**Slide Label: Domain Authority**

| Element | Type | Data |
|---------|------|------|
| Ahrefs Metrics | Row | Domain Rating, URL Rating, Referring Domains |
| SEMrush Metrics | Row | Authority Score, Toxicity Score, Referring Domains |
| Toxicity Breakdown | Row | Toxic %, Potential Toxic %, Non-Toxic % |

---

### SLIDE 25: Summary — Authority
**Slide Label: Summary**

**Structure: 2 Boxes with Issues + Actions only**

| Element | Type | Content |
|---------|------|---------|
| Key Highlight | Text | Single most important authority finding (15-30 words) |
| Observation | Text | Business implication and direction (30 words max) |
| Box 1 | Authority Position | Issues (3 bullets) + Actions (3 bullets) |
| Box 2 | Link Profile Health | Issues (3 bullets) + Actions (3 bullets) |

---

### SLIDE 27: Findings Summary
**Slide Label: SEO Audit Findings Summary**

| Element | Type | Data |
|---------|------|------|
| Header | Text | Dominant theme headline |
| Column 1 | Technical SEO | Badge + Issues (3 bullets) + Actions (3 bullets) |
| Column 2 | Content SEO | Badge + Issues (3 bullets) + Actions (3 bullets) |
| Column 3 | Domain Authority | Badge + Issues (3 bullets) + Actions (3 bullets) |

---

### SLIDE 28: KPI & Benchmark
**Slide Label: KPI & Benchmark**

| Element | Type | Data |
|---------|------|------|
| Table | Targets | Metric, Current, Target, Benchmark |
| Text | Disclaimer | Standard disclaimer text |

**Table Structure:**
| Metric | Current | Target | Benchmark |
|--------|---------|--------|-----------|
| Organic Traffic CTR | {%} | +1% Improvement | CTR 3-5% |
| Ranking Page Position | {position} | 10-50% Improvement | — |
| Organic Traffic | {sessions} | +15% Improvement | — |

---

## Content Rules

### Slide Label
- 2-4 words
- Positioned directly under the title
- Consistent naming per slide type

### Key Message
- 20-30 words maximum
- One sentence
- Explains WHAT + WHY
- Uses {Brand} name

### Observation
- 30 words maximum
- 1-2 sentences
- Connects data to business impact
- Natural language

### Summary Box Structure
**Issues + Actions only (no Impacts)**

Each box contains:
- **Issues:** 3 bullet points maximum
- **Actions:** 3 bullet points maximum

**CRITICAL — SENTENCE FORMULAS:**

**Issue Sentence:** `[What's happening] because [why it's happening]`
- States a concrete, observable problem
- Explains the root cause
- Example: "New audience acquisition is stalled because 78% of traffic comes from branded searches"

**Action Sentence:** `[Solution approach] to [expected outcome]`
- States a specific, implementable task
- Explains the expected result
- Example: "Create 15 informational guides to capture users searching for solutions"

**Anti-Patterns (NEVER USE):**

| ❌ Wrong Issue | ✅ Correct Issue |
|---------------|-----------------|
| "Over-reliance on branded traffic" | "78% of traffic comes from branded searches because no content targets solution-seekers" |
| "Poor keyword rankings" | "Top keywords rank on page 5+ because thin content can't compete with competitor guides" |
| "Meta tag issues" | "340 pages share identical metas because templates weren't customized post-launch" |

| ❌ Wrong Action | ✅ Correct Action |
|----------------|------------------|
| "Fix meta tags" | "Rewrite meta descriptions for top 50 pages to differentiate search listings" |
| "Improve rankings" | "Refresh underperforming content with updated data to push page 2 keywords to page 1" |
| "Build more links" | "Secure 5 editorial links monthly from industry publications to close DR gap" |

---

## Priority Badges

| Badge | Color | When |
|-------|-------|------|
| C (Critical) | #D32F2F | Blocking growth |
| H (High) | #9B2D83 | Significant impact |
| M (Medium) | #FFC107 | Optimization opportunity |
| L (Low) | #FFC107 | Minor improvement |

---

## Generation Order

```
Round 1: 7, 8, 9, 10, 11, 14, 15, 19, 24
Round 2: 18, 20, 21 (if screenshots)
Round 3: 12, 16, 22, 25
Round 4: 27, 28
Round 5: 5 (LAST)
```
