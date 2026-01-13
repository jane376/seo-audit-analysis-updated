# Data Extraction Schemas

> **How to extract data from each SEO tool export.**
> For slide structure, see `TEMPLATE_SPEC.md`
> For benchmarks, see `INTERPRETATION_FRAMEWORK.md`
> For writing voice, see `INSIGHT_ENGINE.md`

**Rule:** This file is REFERENCE only. Extract from user-uploaded files, not samples here.

---

## Data Source → Slide Mapping

| Source | Target Slides |
|--------|---------------|
| GA4 Channel Report | 7, 10 |
| GA4 Countries Report | 7 |
| Google Search Console | 8, 28 |
| SEMrush Domain Overview | 9, 24 |
| SEMrush Site Audit | 11 (screenshot), 19 |
| SEMrush Keyword Gap | 15 |
| Ahrefs Organic Benchmarking | 7, 9, 24 |
| Ahrefs Position Rank | 7 |
| Screaming Frog | 14, 19 |
| PageSpeed Insights | 21 (screenshot) |
| GSC Page Indexing | 18 (screenshot) |
| Schema Test | 20 (screenshot) |

---

## SCHEMA 1: Google Analytics 4

### Channel Report Structure

```
Rows 0-4:   Metadata
Row 5:      Empty
Row 6:      Month numbers
Row 7:      Metric headers
Row 8:      Grand Total
Rows 9-19:  Channel data
```

### Extraction for SLIDE 7

```python
# Traffic distribution
grand_total = df.iloc[8, totals_col]
organic = df.iloc[10, totals_col]
direct = df.iloc[9, totals_col]
referral = df.iloc[11, totals_col]
social = df.iloc[12, totals_col]

organic_pct = (organic / grand_total) * 100
direct_pct = (direct / grand_total) * 100
```

### Extraction for SLIDE 10

```python
# Engagement metrics (Organic Search row)
engagement_rate = df.iloc[10, engagement_col]  # As decimal
engaged_sessions = df.iloc[10, engaged_col]
avg_duration = df.iloc[10, duration_col]  # In seconds
```

---

## SCHEMA 2: Google Search Console

### Sheets Available
- Queries
- Pages
- Countries
- Devices
- Dates

### Extraction for SLIDE 8

```python
# From Dates sheet - aggregate
total_clicks = df['Clicks'].sum()
total_impressions = df['Impressions'].sum()
avg_ctr = (total_clicks / total_impressions) * 100
avg_position = weighted_avg(df['Position'], df['Impressions'])
```

### Extraction for SLIDE 28

```python
# KPI baseline
current_ctr = avg_ctr
current_position = avg_position
current_traffic = total_clicks
```

---

## SCHEMA 3: SEMrush

### Domain Overview Sheet

| Column | Field |
|--------|-------|
| 0 | Domain |
| 1 | Authority Score |
| 2 | Organic Traffic |
| 3 | Organic Keywords |
| 4 | Backlinks |
| 5 | Referring Domains |

Row 1 = Brand, Row 2+ = Competitors

### Extraction for SLIDE 9

```python
# Competitive table
for row in df.iterrows():
    {
        'domain': row['Domain'],
        'authority': row['Authority Score'],
        'traffic': row['Organic Traffic'],
        'keywords': row['Organic Keywords'],
        'page1_keywords': row['Page 1 Keywords'],
        'ref_domains': row['Ref. Domains']
    }
```

### Extraction for SLIDE 24

```python
# Authority metrics
brand_authority = df.iloc[0, 'Authority Score']
brand_ref_domains = df.iloc[0, 'Ref. Domains']
brand_backlinks = df.iloc[0, 'Backlinks']
competitor_avg = df.iloc[1:, 'Authority Score'].mean()
```

### Keyword Gap Sheet — UPDATED FOR SLIDE 15

**NEW EXTRACTION FORMAT: Competitive Position Comparison**

| Column | Field |
|--------|-------|
| 0 | Keyword |
| 1 | Search Volume |
| 2 | {Brand} Position |
| 3 | Competitor 1 Position |
| 4 | Competitor 2 Position |
| 5 | Competitor 3 Position |
| 6 | Keyword Intent |

### Extraction for SLIDE 15 — Keyword Gap Table

```python
# Extract competitive position comparison
keyword_gaps = []
for row in df.iterrows():
    keyword_gaps.append({
        'keyword': row['Keyword'],
        'comp1_position': row['Competitor 1 Position'] or 'Not ranking',
        'comp2_position': row['Competitor 2 Position'] or 'Not ranking',
        'comp3_position': row['Competitor 3 Position'] or 'Not ranking',
        'brand_position': row['{Brand} Position'] or 'Not ranking'
    })

# Sort by search volume descending, take top opportunities
top_gaps = sorted(keyword_gaps, key=lambda x: x['volume'], reverse=True)[:5]
```

### Extraction for SLIDE 15 — Opportunity by Intent

```python
# Group keywords by intent and calculate totals
intent_breakdown = df.groupby('Keyword Intent').agg({
    'Search Volume': 'sum',
    'Keyword': 'count'
}).reset_index()

# Calculate percentage of total
total_volume = intent_breakdown['Search Volume'].sum()
for intent in intent_breakdown.iterrows():
    {
        'category': intent['Keyword Intent'],
        'sample_keywords': get_top_2_keywords(df, intent['Keyword Intent']),
        'total_volume': intent['Search Volume'],
        'percentage': (intent['Search Volume'] / total_volume) * 100
    }
```

**Output Format for Slide 15:**

```
KEYWORD GAP TABLE:
| Keyword | {Comp 1} | {Comp 2} | {Comp 3} | {Brand} Position |
|---------|----------|----------|----------|------------------|
| digital marketing agency | #2 | #4 | #6 | Not ranking |
| seo services singapore | #3 | #7 | #5 | #47 |

OPPORTUNITY BY INTENT:
| Category | Sample Keywords | Total Volume | % of Total |
|----------|-----------------|--------------|------------|
| Informational | "what is seo", "how to rank" | 45,200 | 45% |
| Commercial | "best seo agency", "marketing reviews" | 34,800 | 35% |
```

---

## SCHEMA 4: Ahrefs

### Organic Benchmarking Sheet

Transposed: Competitors in columns, months in rows

| Offset | Metric |
|--------|--------|
| +0 | Avg. organic traffic |
| +1 | Avg. organic pages |
| +2 | Organic position |
| +3 | Referring domains |

### Extraction for SLIDE 7, 9

```python
# Latest month (last row)
brand_traffic = df.iloc[-1, 0]
brand_pages = df.iloc[-1, 1]
brand_rd = df.iloc[-1, 3]
```

### Position Rank Sheet

| Offset | Bucket |
|--------|--------|
| +0 | Rank 1-3 |
| +1 | Rank 4-10 |
| +2 | Rank 11-20 |
| +3 | Rank 21-50 |

### Extraction for SLIDE 7

```python
# Position distribution
latest = df.iloc[-1]
position_dist = {
    'Rank 1-3': latest[0],
    'Rank 4-10': latest[1],
    'Rank 11-20': latest[2],
    'Rank 21+': latest[3]
}
total_keywords = sum(position_dist.values())
```

---

## SCHEMA 5: Screaming Frog

### Website Issues Sheet

| Column | Header |
|--------|--------|
| 0 | Issue Name |
| 1 | Issue Type |
| 2 | Issue Priority |
| 3 | URLs |
| 4 | % of Total |

### Extraction for SLIDE 14 (Meta Issues)

```python
meta_prefixes = ['Page Titles:', 'Meta Description:', 'H1:', 'H2:']
meta_issues = df[df['Issue Name'].str.startswith(tuple(meta_prefixes))]
```

### Extraction for SLIDE 19 (Technical Issues)

```python
# All non-meta issues
technical = df[~df['Issue Name'].str.startswith(tuple(meta_prefixes))]

# Split into two tables: Higher Priority and Medium Priority
higher_priority = technical[technical['Issue Priority'].isin(['High', 'Critical'])]
medium_priority = technical[technical['Issue Priority'] == 'Medium']
```

### Priority Mapping

| SF Priority | SF Type | Slide Priority |
|-------------|---------|----------------|
| High | Issue | C |
| High | Warning | H |
| Medium | Issue | H |
| Medium | Warning | M |
| Low | Any | L |

---

## SCHEMA 6: SEMrush Site Audit (Screenshot for SLIDE 11)

**⚠️ SLIDE 11 uses screenshot only — no data extraction needed**

### What to Capture in Screenshot

| Element | Location |
|---------|----------|
| Health Score | Large percentage gauge |
| Pages Crawled | Metric card |
| Total Issues | Metric card |
| Issue Categories | Breakdown chart/bars |

### Screenshot Guidance

1. Navigate to SEMrush > Site Audit > Overview
2. Capture the top section showing:
   - Health Score (percentage gauge)
   - Pages Crawled count
   - Total Issues count
   - Issue category breakdown
3. Do NOT include individual issue listings
4. Save as PNG for insertion into slide

### Interpretation (for Key Message/Observation)

```python
# Use screenshot data to write interpretation
# Focus on:
health_status = "healthy" if score > 80 else "needs attention" if score > 60 else "critical"
issue_scale = "minor" if total < 500 else "moderate" if total < 2000 else "significant"
primary_category = "identify dominant issue category from breakdown"
```

---

## SCHEMA 7: PageSpeed Insights (Screenshot)

### What to Extract

| Element | Location |
|---------|----------|
| Performance Score | Large circle |
| LCP | Field/Lab data |
| INP/TBT | Field/Lab data |
| CLS | Field/Lab data |

### Color Interpretation

| Color | Status |
|-------|--------|
| Green | Good |
| Orange | Needs Improvement |
| Red | Poor |

---

## SCHEMA 8: GSC Page Indexing (Screenshot)

### What to Extract

| Element | Description |
|---------|-------------|
| Green box | Indexed count |
| Grey box | Not Indexed count |
| Table | Blocking reasons + counts |

### Calculation

```python
indexation_ratio = (indexed / (indexed + not_indexed)) * 100
```

---

## Data Quality Checks

| Check | Validation |
|-------|------------|
| Date range | At least 6 months |
| Non-zero | Clicks/sessions > 0 |
| Competitors | ≥ 3 for comparison |
| Tool alignment | Same time period |

---

## Cross-Source Validation

| Metric | Primary | Validation |
|--------|---------|------------|
| Organic Traffic | GA4 | GSC Clicks |
| Keywords | SEMrush | Ahrefs |
| Referring Domains | Ahrefs | SEMrush |

If sources conflict, prefer larger sample size or more recent data.

---

## Summary Slide Data Flow

### SLIDE 12 — Issues + Actions from:
- **Box 1 (Traffic Acquisition):** Slides 7 + 8
- **Box 2 (Market Position):** Slides 9 + 10
- **Box 3 (Technical Foundation):** Slide 11

### SLIDE 16 — Issues + Actions from:
- **Box 1 (On-Page Optimization):** Slide 14
- **Box 2 (Keyword Coverage):** Slide 15

### SLIDE 22 — Issues + Actions from:
- **Box 1 (Crawl & Indexing):** Slides 18 + 19
- **Box 2 (Structured Data):** Slide 20
- **Box 3 (Page Performance):** Slide 21

### SLIDE 25 — Issues + Actions from:
- **Box 1 (Authority Position):** Slide 24
- **Box 2 (Link Profile Health):** Slide 24

### SLIDE 5 (Executive Summary) — Problem-Cause-Consequence from:
- **General Overview:** Slide 12
- **Content SEO:** Slide 16
- **Technical SEO:** Slide 22
- **Domain Authority:** Slide 25
