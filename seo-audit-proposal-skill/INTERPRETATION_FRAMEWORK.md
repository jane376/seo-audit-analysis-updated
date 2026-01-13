# Interpretation Framework

> **Benchmarks, thresholds, and priority logic.**
> For slide structure, see `TEMPLATE_SPEC.md`
> For writing voice, see `INSIGHT_ENGINE.md`
> For data extraction, see `DATA_SCHEMAS.md`

---

## SLIDE 7: Organic Traffic

### Traffic Source Benchmarks

| Organic % | Status | Interpretation |
|-----------|--------|----------------|
| > 40% | Healthy | Strong organic foundation |
| 30-40% | Acceptable | Room for improvement |
| 20-30% | Concerning | Over-reliance on other channels |
| < 20% | Critical | Organic severely underleveraged |

### Position Distribution Analysis

| Position | Value | Opportunity |
|----------|-------|-------------|
| Rank 1-3 | Highest CTR | Defend and expand |
| Rank 4-10 | Page 1, lower CTR | Optimize for featured snippets |
| Rank 11-20 | Page 2 | Quick wins — push to page 1 |
| Rank 21+ | Low visibility | Long-term opportunity |

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| Organic < 20% | C |
| Organic 20-30% AND declining | H |
| >50% keywords on page 2+ | H |
| Organic 30-40%, stable | M |
| Organic > 40%, growing | L |

---

## SLIDE 8: GSC Analysis

### CTR Benchmarks by Position

| Position | Expected CTR |
|----------|--------------|
| 1 | 25-35% |
| 2 | 12-18% |
| 3 | 8-12% |
| 4-10 | 2-8% |
| 11-20 | 1-2% |
| 21+ | <1% |

### Overall CTR Assessment

| CTR | Status |
|-----|--------|
| > 3% | Strong |
| 2-3% | Acceptable |
| 1-2% | Below average |
| < 1% | Critical |

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| CTR < 1% AND avg position > 20 | C |
| CTR declining > 20% YoY | H |
| CTR 1-2% | H |
| CTR 2-3% | M |
| CTR > 3% | L |

---

## SLIDE 9: Competitive Benchmarking

### Competitive Position Classification

| Traffic vs Leader | Position |
|-------------------|----------|
| < 10% | Distant follower |
| 10-25% | Follower |
| 25-50% | Challenger |
| 50-100% | Competitor |
| > 100% | Leader |

### Authority Gap Impact

| Gap (points) | Impact |
|--------------|--------|
| > 20 | Severe disadvantage on competitive keywords |
| 10-20 | Meaningful disadvantage |
| 5-10 | Slight disadvantage |
| < 5 | Competitive |

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| Ranks last on 3+ metrics | C |
| < 25% of leader's traffic | H |
| Authority gap > 15 points | H |
| < 50% of leader's traffic | M |
| Competitive on most metrics | L |

---

## SLIDE 10: User Engagement

### Engagement Benchmarks

| Metric | Good | Average | Poor |
|--------|------|---------|------|
| Engagement Rate | > 60% | 40-60% | < 40% |
| Session Duration | > 3 min | 1-3 min | < 1 min |
| Pages/Session | > 2.5 | 1.5-2.5 | < 1.5 |

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| Engagement < 40% | H |
| Engagement declining > 15% | H |
| Engagement 40-60% | M |
| Engagement > 60% | L |

---

## SLIDE 11: Site Health

### Health Score Interpretation

| Score | Status | Interpretation |
|-------|--------|----------------|
| > 90% | Excellent | Strong technical foundation, maintain vigilance |
| 80-90% | Good | Minor optimizations available |
| 70-80% | Acceptable | Address accumulated technical debt |
| 60-70% | Concerning | Priority fixes needed before growth initiatives |
| < 60% | Critical | Technical barriers blocking organic potential |

### Screenshot Interpretation Guidelines

**⚠️ Use screenshot only — no individual issue tables on this slide**

When interpreting the SEMrush Site Health screenshot:

1. **Health Score Assessment:**
   - State the overall score
   - Compare to benchmark (80%+ is healthy)
   - Explain what it means for crawl efficiency

2. **Issue Scale Assessment:**
   - Note total issues count
   - Characterize as minor (<500), moderate (500-2000), or significant (>2000)
   - Relate to site size (pages crawled)

3. **Category Focus:**
   - Identify dominant issue categories visible in breakdown
   - Note if errors vs warnings are primary
   - Avoid listing specific issues (save for Slide 19)

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| Health < 60% | C |
| Any 5xx errors visible | C |
| Health 60-70% | H |
| Health declining > 10 points | H |
| Health 70-80% | M |
| Health > 80% | L |

### Example Interpretation (40-50 words)

> "The site audit reveals a solid technical foundation with room for optimization. Most issues fall into redirect management and meta tag categories rather than critical server errors. Crawl efficiency could improve by addressing the accumulated medium-priority items, freeing Google to focus on valuable content."

---

## SLIDE 14: Meta Tags & Headings

### Issue Volume Thresholds

| % of Site Affected | Severity |
|--------------------|----------|
| > 50% | Critical |
| 30-50% | High |
| 10-30% | Medium |
| < 10% | Low |

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| > 50% pages with meta issues | C |
| Missing H1 on key pages | H |
| > 30% title issues | H |
| 10-30% meta issues | M |
| < 10% meta issues | L |

---

## SLIDE 15: Keyword Gap

### Gap Volume Assessment

| Gap Count | Opportunity |
|-----------|-------------|
| > 1,000 | Major expansion opportunity |
| 500-1,000 | Significant gaps |
| 100-500 | Moderate gaps |
| < 100 | Minor gaps |

### Competitive Position Interpretation

When analyzing the keyword gap table:

| {Brand} Position | Interpretation |
|------------------|----------------|
| Not ranking | Complete gap — competitors own this query |
| #50+ | Effectively invisible — needs dedicated content |
| #11-50 | Page 2+ — opportunity for optimization |
| #4-10 | Competitive — needs content enhancement |
| #1-3 | Defensive position — maintain and expand |

### Intent Distribution Guidance

| Intent Dominance | Strategic Implication |
|------------------|----------------------|
| Informational > 60% | Content hub opportunity |
| Commercial > 40% | Comparison/review content needed |
| Transactional > 30% | Service/product pages priority |
| Navigational > 20% | Brand awareness building needed |

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| > 1,000 gaps with high-volume keywords | H |
| Competitors ranking #1-3 where {Brand} not ranking | H |
| 500-1,000 gaps | H |
| 100-500 gaps | M |
| < 100 gaps | L |

---

## SLIDE 18: Crawlability (Conditional)

### Indexation Ratio

| Indexed % | Status |
|-----------|--------|
| > 90% | Excellent |
| 70-90% | Good |
| 50-70% | Concerning |
| < 50% | Critical |

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| < 50% indexed | C |
| 50-70% indexed | H |
| 5xx blocking indexation | C |
| 70-90% indexed | M |
| > 90% indexed | L |

---

## SLIDE 19: Technical Issues

### Category Priority

| Category | Default Priority |
|----------|------------------|
| Server errors (5xx) | C |
| Broken links | H |
| Redirect issues | H |
| Security headers | M |
| Image optimization | L |

---

## SLIDE 20: Schema (Conditional)

### Schema Health

| Status | Priority |
|--------|----------|
| Errors on revenue pages | C |
| > 50% pages with errors | H |
| Warnings only | M |
| All valid | L |

---

## SLIDE 21: PageSpeed (Conditional)

### Performance Thresholds

| Score | Status | Priority |
|-------|--------|----------|
| < 50 | Poor | C (if CWV also poor) or H |
| 50-89 | Needs Improvement | M (or H if CWV poor) |
| 90+ | Good | L |

### Core Web Vitals

| Metric | Good | Needs Improvement | Poor |
|--------|------|-------------------|------|
| LCP | ≤ 2.5s | 2.5-4s | > 4s |
| INP | ≤ 200ms | 200-500ms | > 500ms |
| CLS | ≤ 0.1 | 0.1-0.25 | > 0.25 |

---

## SLIDE 24: Domain Authority

### Authority Benchmarks

| Score | Competitive Position |
|-------|---------------------|
| 70+ | Strong — can compete for difficult keywords |
| 50-69 | Moderate — focus on medium-difficulty |
| 30-49 | Building — target low-difficulty |
| < 30 | Foundational link building needed |

### Toxicity Assessment

| Toxic % | Risk | Action |
|---------|------|--------|
| < 5% | Low | Monitor quarterly |
| 5-10% | Medium | Review and selective disavow |
| > 10% | High | Comprehensive disavow |

### Priority Assignment

| Condition | Priority |
|-----------|----------|
| Authority gap > 20 points | C |
| Authority gap 10-20 points | H |
| Toxicity > 10% | H |
| Authority gap 5-10 points | M |
| Authority competitive | L |

---

## Summary Slide Format (12, 16, 22, 25)

### Structure: Issues + Actions Only

Each summary slide uses boxes representing the key areas discussed in that section. **No "Impact" section — only Issues and Actions.**

| Element | Content | Limit |
|---------|---------|-------|
| Key Highlight | Single most important finding | 15-30 words |
| Observation | Business implication and direction | 30 words max |
| Box Issues | Bullet points identifying problems | 3 bullets max |
| Box Actions | Bullet points recommending solutions | 3 bullets max |

### Slide 12 — Where {Brand} Stands Today

| Box | Title | Source |
|-----|-------|--------|
| 1 | Traffic Acquisition | Slides 7 + 8 |
| 2 | Market Position | Slides 9 + 10 |
| 3 | Technical Foundation | Slide 11 |

### Slide 16 — Content Visibility Gaps

| Box | Title | Source |
|-----|-------|--------|
| 1 | On-Page Optimization | Slide 14 |
| 2 | Keyword Coverage | Slide 15 |

### Slide 22 — Technical SEO

| Box | Title | Source |
|-----|-------|--------|
| 1 | Crawl & Indexing | Slides 18 + 19 |
| 2 | Structured Data | Slide 20 |
| 3 | Page Performance | Slide 21 |

### Slide 25 — Domain Authority

| Box | Title | Source |
|-----|-------|--------|
| 1 | Authority Position | Slide 24 |
| 2 | Link Profile Health | Slide 24 |

---

## SLIDE 5: Executive Summary Format

### Problem → Cause → Consequence Framework

**⚠️ NO DATA POINTS in Executive Summary**

Each box must follow this structure:
1. **Problem:** What is the current condition?
2. **Cause:** Why is this happening?
3. **Consequence:** What does this mean for the business?

Write as connected prose (50-60 words), not bullet points.

### Box Interpretation Guidelines

| Box | Problem Focus | Cause Focus | Consequence Focus |
|-----|---------------|-------------|-------------------|
| General Overview | Overall SEO health | Root cause of limitations | Business growth impact |
| Content SEO | Content visibility gaps | Why content isn't ranking | Traffic/revenue missed |
| Technical SEO | Technical foundation status | What's creating friction | Crawl/index impact |
| Domain Authority | Trust signal position | Why competitors rank higher | Ranking ceiling |

### Example Format

**❌ Data-focused (Wrong):**
> "Organic traffic accounts for 22% of total sessions, CTR is 0.24%, and authority score is 22 points below the competitor average of 34."

**✅ Problem-Cause-Consequence (Correct):**
> "{Brand}'s website attracts visitors who already know the brand, but struggles to capture new audiences actively searching for solutions. This over-reliance on direct traffic stems from limited organic search visibility, meaning potential customers are finding competitors instead—leaving significant revenue untapped."

---

## SLIDE 28: KPI Targets

### Target Setting Logic

```
CTR Target:
- Current < 2% → Target: +1% absolute
- Current 2-4% → Target: +0.5%
- Current > 4% → Target: maintain

Position Target:
- Current > 20 → Target: 30-50% improvement
- Current 10-20 → Target: 20-30% improvement
- Current < 10 → Target: 10-15% improvement

Traffic Target:
- Standard: +15% over 6 months
- Aggressive (major fixes): +25%
- Conservative (competitive market): +10%
```

---

## Cross-Slide Consistency

### The Story Arc

1. **Slides 5-6:** Overview (SLIDE 5 LAST)
2. **Slides 7-12:** Traffic reality
3. **Slides 13-16:** Content gaps
4. **Slides 17-22:** Technical barriers
5. **Slides 23-25:** Authority position
6. **Slides 26-28:** Path forward

### Consistency Rules

1. Numbers must match across slides
2. Issues in summaries must appear in detail slides
3. Priorities must align throughout
4. Actions must be specific
5. Slide 5 pulls from summaries only — no new insights
6. Summary slides use Issues + Actions only — no Impacts

### Priority Consistency Check

Before finalizing, verify:
- [ ] Highest priority issue is reflected in Slide 5
- [ ] Summary slide priorities match detail slide priorities
- [ ] Slide 27 consolidates correctly from summaries
- [ ] Slide 28 KPIs align with priority areas
