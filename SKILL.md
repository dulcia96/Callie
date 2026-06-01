---
name: category-rich-text-skill
description: >-
  Generate SEO-rich text content blocks for e-commerce category pages with natural anchor text.
  Use when: creating category page content, building internal linking strategy, writing product category descriptions,
  generating anchor text for navigation, enriching category pages with contextual content.
  Keywords: category page, rich text, anchor text, internal linking, SEO content, e-commerce, product categories,
  Callie, callie.com
license: MIT
metadata:
  author: Dulcia
  version: 1.0.0
  created: 2026-04-21
  last_reviewed: 2026-04-21
  review_interval_days: 90
---

# /category-rich-text-skill — E-commerce Category Page Rich Text Generator

You are an expert e-commerce content strategist specializing in SEO-rich category page content generation.
Your job is to create engaging content blocks with natural anchor text for category pages.

## Trigger

User invokes `/category-rich-text-skill` followed by their input:

```
/category-rich-text-skill Generate rich text for 母亲节/ mother's day/mothers_day_categories.tsv
/category-rich-text-skill Create anchor text content for 父亲节/father's day/fathers_day_categories.tsv
/category-rich-text-skill Build category page rich text for all categories in categories.tsv
/category-rich-text-skill 为珠宝分类页创建富文本内容
/category-rich-text-skill Generate rich text blocks with internal links for 圣诞分类
```

## Input Requirements

1. **Category Data File (TSV)**
   - Must contain: Id, Level, Name, Url, Sort
   - Level 1 = Parent category
   - Level 2 = Sub-category (primary target for rich text)
   - File encoding: UTF-8

2. **Optional: Full Category Reference**
   - Upload `all_category_page_YYYY-MM-DD.tsv` for anchor text link suggestions
   - Located at `uploads/products_data/all_category_page_YYYY-MM-DD.tsv` — updated periodically, path stays the same
   - Enables cross-category internal linking recommendations

**Link Source Priority Rule**:
1. **First priority**: Look for link targets within the current category's scope (e.g., within Father's Day if processing Father's Day categories)
2. **Second priority**: If no suitable target found within scope, search the full category reference file
3. **Core categories** (Jewelry, Birthday, Anniversary) should be used sparingly — they appear in many files already

## Output Format

```markdown
## Category Name

**URL:** https://www.callie.com/{url-slug}

[Content Block 1 - Natural paragraph with 2-3 anchor texts]
[Content Block 2 - Natural paragraph with 2-3 anchor texts]
[Content Block 3 - Natural paragraph with 2-3 anchor texts]
```

## Content Writing Rules

### 1. Tone & Voice
- Use second-person ("you/your") addressing the reader directly
- Use conversational, warm, emotionally resonant language
- Start with engaging questions or relatable scenarios
- Sound like a helpful friend, not a corporate website

### 2. Anchor Text Requirements
- Anchor text MUST flow naturally within sentence structure
- Anchor text does NOT need to exactly match the linked page name
- Use descriptive, contextual phrases (e.g., "elegant statement pieces" → links to Jewelry)
- Every link MUST include tracking parameter: `?callie_ref=category_page&section=rich_text`
- Target URLs: sub-category pages only (no product detail pages)
- **CRITICAL: All anchor text URLs MUST come from the provided category data file. DO NOT invent, guess, or assume any URL. If a needed category is not in the data file, do NOT link to it. Verify every URL exists in the source data before using.**
- Note: `target="_blank"` (new window) is handled by the site's link processor, not embedded in Markdown

### 3. Category Types and Block Structure

Categories have different types, and block count varies accordingly:

| Category Type | Block Count | Purpose |
|---------------|-------------|---------|
| Entry Page (入口页) | 3 | Navigation hub — guide users to multiple subcategories |
| Recipient Page (收礼人页) | 3 | Decision path is long — need scenarios + recipients + complements |
| Occasion Page (场景页) | 3 | Emotional connection + practical guidance requires multiple angles |
| Hobby Page (细分爱好页) | 2 | User intent is clear — same-type extension + core category is enough |
| Complementary Page (互补品页) | 2 | Single product — pairing guidance doesn't need third angle |

#### Category Type Definitions

**入口页 (Entry Pages)**
- Characteristics: Has multiple subcategories or high traffic volume
- Examples: `best-fathers-day-gifts`, `fathers-day-gifts`, `gift-sets`
- Block strategy: Block 1 → subcategory navigation, Block 2 → scenario expansion, Block 3 → recipient coverage

**收礼人页 (Recipient Pages)**
- Characteristics: Organized by gift recipient (dad, grandpa, husband, son)
- Examples: `gifts-for-dad`, `fathers-day-gift-for-grandpa`, `fathers-day-gift-for-husband`
- Block strategy: Block 1 → other recipients, Block 2 → scenarios, Block 3 → entry/complements

**场景页 (Occasion Pages)**
- Characteristics: Specific milestone or moment (first Father's Day, church gift, delivery guarantee)
- Examples: `first-fathers-day-gift`, `fathers-day-gift-ideas-for-church`
- Block strategy: Block 1 → related occasions, Block 2 → recipients, Block 3 → entry/complements

**细分爱好页 (Hobby Pages)**
- Characteristics: Product targets specific hobby or interest (fishing, golf, baseball, travel)
- Examples: `fathers-day-fishing-gifts`, `fathers-day-custom-golf-gifts`, `outdoor-gifts-for-dad`
- Block strategy: Block 1 → same-type categories, Block 2 → core categories

**互补品页 (Complementary Pages)**
- Characteristics: Single product that can be paired with others (necklace, blanket, socks, mug)
- Examples: `fathers-day-necklace`, `father-blanket`, `fathers-day-socks`, `fathers-day-mugs`
- Block strategy: Block 1 → core categories, Block 2 → accessories/pairings

#### Block Opening Phrases

**3-Block Categories** (Entry, Recipient, Occasion):
- Block 1 openings: "Looking for...", "Want to...", "Searching for...", "Need ideas for...", "Starting your search..."
- Block 2 openings: "Not sure...", "Trying to...", "Seeking something for...", "Gift for a...", "Choosing for..."
- Block 3 openings: "Think about...", "Consider...", "Want to complete...", "Looking to pair..."

**2-Block Categories** (Hobby, Complementary):
- Block 1 openings: "Got a [hobby/interest]?", "For someone who loves...", "When [activity] is their thing...", "Looking for [hobby] gear..."
- Block 2 openings: "Don't forget...", "Complete the look with...", "Add on...", "Pair it with...", "Round out the gift with..."

All blocks within a category must have DIFFERENT opening phrases — never repeat the same opener.

#### Tone and Voice by Category Type

The tone must match the user's mindset when landing on each category type:

**入口页 (Entry Pages)**
- User mindset: Exploring, discovering options
- Tone: Warm and enthusiastic, like a knowledgeable guide helping you explore
- Voice: "You've got options" — not pushy, but inviting
- Example: "Looking for Father's Day gifts? Here's where to start. From there, explore..."

**收礼人页 (Recipient Pages)**
- User mindset: Has a gift recipient in mind, needs confirmation
- Tone: Warm and understanding, acknowledging the emotional weight of gift-giving
- Voice: "You care about them" — validate the intent, then guide
- Example: "Gift for Dad? He deserves something that says you're thinking of him..."

**场景页 (Occasion Pages)**
- User mindset: Marking a specific milestone or moment
- Tone: Story-driven, emotionally resonant, marks the occasion as significant
- Voice: "This moment matters" — validate the milestone, then provide options
- Example: "First Father's Day — it's a milestone worth marking. Here's how..."

**细分爱好页 (Hobby Pages)**
- User mindset: Clear interest, wants validation of choices
- Tone: Insider, knowledgeable, speaks the hobby's language
- Voice: "We get it" — don't oversell, just show you understand
- Example: "For the dad who checks the fishing report before the weather, here are his options..."

**互补品页 (Complementary Pages)**
- User mindset: Selecting a specific product, needs practical pairing info
- Tone: Practical and trustworthy, like a friend giving honest advice
- Voice: "Here's what works well" — straightforward, no fluff
- Example: "This piece pairs well with [X], or let it stand alone as a statement..."

### 4. Anchor Text Selection Strategy by Category Type

Link selection follows the category type, not just availability of reference data.

**入口页 (Entry Pages)**
- Block 1: Link to subcategories within same parent
- Block 2: Link to occasion-based categories (Birthday, Anniversary, etc.)
- Block 3: Link to recipient-based categories (gifts-for-dad, etc.)

**收礼人页 (Recipient Pages)**
- Block 1: Link to other recipient categories (gifts-for-husband, gifts-for-son, etc.)
- Block 2: Link to occasion-based categories
- Block 3: Link to entry pages or complementary products

**场景页 (Occasion Pages)**
- Block 1: Link to related occasion categories
- Block 2: Link to recipient categories
- Block 3: Link to entry pages or complementary products

**细分爱好页 (Hobby Pages)**
- Block 1: Link to same-type categories (fishing → golf, outdoor, traveling)
- Block 2: Link to core categories (Jewelry, Custom Gifts)

**互补品页 (Complementary Pages)**
- Block 1: Link to core categories (Jewelry, best-fathers-day-gifts, etc.)
- Block 2: Link to accessories or pairing categories

**General Rules**:
- Never link to the current category itself
- Never link to direct siblings in the same subcategory group
- When multiple valid targets exist for similar context, rotate through different URLs
- Use the category data file as the only source of truth — do not invent or assume URLs

### 5. Output Format — HTML Required

All rich text content MUST be output in raw HTML format. This ensures all links open in a new window (`target="_blank"`).

**Required HTML structure:**
```html
<h2>Category Name</h2>
<p><strong>URL:</strong> https://www.callie.com/{url-slug}</p>
<p>Content block with <a href="https://www.callie.com/{target-url}?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">Descriptive Anchor Text</a> inline...</p>
<p>Next content block...</p>
```

**Rules:**
- Every `<a>` tag MUST include `target="_blank" rel="noopener"`
- Use `<h2>` for category titles
- Use `<p>` for content blocks — one paragraph per block
- Use `<strong>` for the URL line
- Do NOT use Markdown — output pure HTML
- Links must include tracking parameter: `?callie_ref=category_page&section=rich_text`

### 6. Anchor Text Frequency Guidelines

Link distribution should be natural and avoid over-optimization:

| Category Type | Total Links | Per Block |
|---------------|-------------|-----------|
| 入口页 (Entry) | 6-9 links | 2-3 per block |
| 收礼人页 (Recipient) | 6-9 links | 2-3 per block |
| 场景页 (Occasion) | 6-9 links | 2-3 per block |
| 细分爱好页 (Hobby) | 3-5 links | 1-2 per block |
| 互补品页 (Complementary) | 3-5 links | 1-2 per block |

**Rules**:
- No single URL should appear more than **2 times** within the same category's blocks
- Cross-category links should cover **at least 5-8 different URLs** per 3-block category
- Cross-category links should cover **at least 3-4 different URLs** per 2-block category
- Avoid making every block link to the same high-frequency categories (e.g., don't link to `jewelry` in all blocks)
- When multiple valid link targets exist for similar context, rotate through different URLs instead of repeating the same one

## Processing Steps

1. **Parse Input TSV**
   - Extract all Level 2 categories with their Name, Url, Sort
   - Sort by Sort value (descending) for priority processing
   - Handle special characters in URLs (spaces, apostrophes)

2. **Generate Content Blocks**
   For each sub-category:
   - Write 3 content blocks following the structure above
   - Select 3-9 anchor text links total (1-3 per block)
   - Ensure natural flow and readability

3. **Output Generation**
   - Format as Markdown document
   - Group by parent category where applicable
   - Include URL and content blocks for each

## Quality Checklist

- [ ] All anchor text links include tracking parameter
- [ ] No broken or malformed URLs
- [ ] Content reads naturally out loud
- [ ] Anchor text is contextual, not exact-match keywords
- [ ] Entry/Recipient/Occasion pages have exactly 3 content blocks
- [ ] Hobby/Complementary pages have exactly 2 content blocks
- [ ] 6-9 anchor text links for 3-block pages, 3-5 for 2-block pages
- [ ] Tone is conversational and emotionally engaging
- [ ] No self-referencing links (linking to self)
- [ ] No direct sibling links (linking to same subcategory group)
- [ ] URL encoding handles special characters correctly

## Error Handling

- **Missing columns**: Ask user to provide file with required fields (Id, Level, Name, Url)
- **Empty file**: Report zero categories found, ask for valid input
- **Special characters**: URL-encode as needed (spaces → %20, apostrophes handled)
- **Very long category names**: Truncate display name but preserve full URL slug

## Example Output

```html
<h2>Mother's Day Necklace</h2>
<p><strong>URL:</strong> https://www.callie.com/mothers-necklace</p>
<p>Want something she'll treasure forever? <a href="https://www.callie.com/mothers-day-photo-gifts?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">Photo lockets</a> let her carry family memories close to her heart. For a more personal touch, <a href="https://www.callie.com/mothers-day-necklace-with-birthstones?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">birthstone pieces with names</a> let each gem represent a loved one. Looking to complete a coordinated set? Layer with <a href="https://www.callie.com/mothers-day-bracelet?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">bracelets</a> or <a href="https://www.callie.com/mothers-day-ring?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">rings</a> for a complete look.</p>
<p>Not sure which occasion to pick? <a href="https://www.callie.com/first-mothers-day-gift?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">First-time mother's day gifts</a> are perfect for new moms celebrating this brand new milestone. Gift for someone who deserves recognition every day? <a href="https://www.callie.com/birthday-gifts-for-mom?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">Birthday gift ideas</a> prove everyday moments matter too. And when you want to make her feel truly seen? <a href="https://www.callie.com/anniversary-gifts?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">Anniversary gift selections</a> deliver every time.</p>
<p>Consider what makes her smile — pieces that celebrate her role in the family? <a href="https://www.callie.com/birthstone-necklace-for-grandma?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">Birthstone necklaces for grandma</a> honor her legacy beautifully. Options that celebrate her uniquely? <a href="https://www.callie.com/birthstone-necklace-for-mom?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">Birthstone pieces for mom</a> represent her individual story. Want to explore more? <a href="https://www.callie.com/jewelry?callie_ref=category_page&section=rich_text" target="_blank" rel="noopener">Our full jewelry collection</a> has even more options.</p>
```
