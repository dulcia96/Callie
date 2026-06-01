# Category TSV Format Reference

## Required Columns

| Column Name | Description | Example |
|-------------|-------------|---------|
| Id | Unique category identifier | 3, 784, 4869 |
| Level | Category hierarchy level (1=parent, 2=child) | 1, 2 |
| Pid | Parent category ID (0 for Level 1) | 0, 3 |
| Name | Category display name | Mother's Day, Necklace |
| Url | URL slug (relative to callie.com) | mothers-day-necklace |
| Sort | Sorting/ranking priority (higher = more important) | 1300, 393 |
| Num | Product count (optional) | 4375, 28 |
| Status | Enable/disable status | 启用, 禁用 |

## Example TSV Structure

```
Id	Level	Pid	Name	Url	Image	Remark	Sort	Num	ÓÐÐ§ÊýÁ¿	Status	Ô´Õ¾Id	·ÖÀàÅÅÐò	ÅÅÐò±êÇÇ	Createtime	Õ¹¿ª
3	1	'-	Mother's Day	mothers-day-gifts			1300	4375	4375	ÆÔÓÃ	0	Ä¬ÈÃÅÅÐò	ÆÔÓÃ	3/18/2020 13:33
784	2	3	NECKLACE	Mom Necklace with Kids Names	mom-necklace-with-kids-names			393	28	28	ÆÔÓÃ	0	Ä¬ÈÃÅÅÐò	½ûÓÃ	6/16/2022 13:35
```

## Processing Notes

- Sort column determines processing priority (higher Sort = higher priority = processed first)
- Level 1 categories are typically parent hubs (e.g., "Mother's Day", "Jewelry")
- Level 2 categories are the primary targets for rich text generation
- URL slug is relative (e.g., "mothers-day-necklace" → https://www.callie.com/mothers-day-necklace)

## Cross-Category Linking Matrix

For Mother's Day categories, typical link targets:

| Source Category | Target Categories |
|----------------|-------------------|
| Necklace | Bracelet, Ring, Jewelry, Photo Necklace, Birthstone Necklace |
| Bracelet | Necklace, Ring, Jewelry, Birthstone Bracelet |
| Ring | Bracelet, Necklace, Jewelry, Birthstone Ring |
| Mug | Blanket, Decorations, Bracelet, Jewelry |
| Apparel | T-shirt, Accessories, Blanket |

## Anchor Text Patterns

### Descriptive → Descriptive
- "statement pieces" → Jewelry collection
- "elegant pieces" → Gold-plated collection
- "sparkle with meaning" → Birthstone collection

### Emotional → Descriptive
- "treasure forever" → Photo lockets
- "daily reminder" → Everyday bracelets
- "cozy moments" → Picture blankets

### Functional → Descriptive
- "morning ritual" → Personalized mugs
- "stack for layers" → Name necklaces
- "complete the look" → Matching sets
