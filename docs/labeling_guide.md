# Labeling Guide for E-Commerce NER Project (v1.2)

- [Labeling Guide for E-Commerce NER Project (v1.2)](#labeling-guide-for-e-commerce-ner-project-v12)
  - [Introduction](#introduction)
  - [Task Guidelines](#task-guidelines)
  - [Entity Types](#entity-types)
  - [Span-Selection Rules](#span-selection-rules)
  - [Entity-Specific Examples](#entity-specific-examples)
    - [PRODUCT](#product)
    - [BRAND](#brand)
    - [PRICE](#price)
    - [FEATURE](#feature)
    - [COLOR](#color)
    - [SIZE](#size)
  - [Confidence Field](#confidence-field)
  - [Comments Box](#comments-box)
  - [Ambiguity Rules](#ambiguity-rules)
    - [Misspellings](#misspellings)
    - [Conflict Resolution and Overlapping Labels](#conflict-resolution-and-overlapping-labels)
    - [Common Ambiguous Cases](#common-ambiguous-cases)
      - [Gendered Clothing](#gendered-clothing)
      - [Brand vs Product Name Overlap](#brand-vs-product-name-overlap)
      - [Marketing terms](#marketing-terms)
      - [Bundles](#bundles)
      - [Accessories](#accessories)
      - [Packs and Multiple Items](#packs-and-multiple-items)

## Introduction

E-commerce merchants often use vague or unstructured product descriptions, which may hinder consumers from efficiently determining if an item meets their needs or preferences.

To improve search accuracy and discoverability of products, this project will focus on creating a dataset of annotated standardized keywords.

The goal is to systematically annotate key entities in product descriptions, ensuring labels match the definitions provided.

## Task Guidelines

For this project, Named Entity Recognition (NER) entities will be applied to different parts of a product description, assigning a confidence score per data point. Optionally, a comment can be written for any entry. In ambiguous cases, annotators should consult the [Ambiguity Rules](#ambiguity-rules) section for clarification.

## Entity Types

| Entity | Definition | Examples | Notes |
| --- | --- | --- | --- |
| `PRODUCT` | The main item being sold. | “Nintendo Switch 2 System”, “Samsung Galaxy S25 Ultra” | Include model names if part of the product. |
| `BRAND` | Manufacturer or brand. | “Sony”, “Apple” | Do not include retailer names unless they are the brand. |
| `PRICE` | Monetary Value. | “$29.99”, “USD 120”, “Thirty-nine dollars and ninety-nine cents” | Include numeric and spelled-out versions of prices. |
| `FEATURE` | Product characteristic or specification. | “128GB storage”, “water-resistant” | Do not annotate marketing phrases such as “Top-rated product”. |
| `COLOR` | The color of the product. | “Champagne White”, “black” | Include the entire description of the color. E.g., include “Champagne” in “Champagne White” |
| `SIZE` | The size of the product. | “12x20 inch”, “Size 10” | Do not annotate size claims. E.g., “Compact size”. |

## Span-Selection Rules

These are the global span rules for all entity types.

- Annotate the smallest complete span that fully represents the entity.
- Do not include surrounding punctuation unless required.
- Do not label the same word more than once unless absolutely needed.
- Do not include unnecessary whitespace in your span; Whitespace should only be included if there is a natural space between words.
- See [Conflict Resolution and Overlapping Labels](#conflict-resolution-and-overlapping-labels) for rules on overlapping entities.

**Correct Example:**

`Google` `Chromecast (3rd Generation) Media Streamer` - `Black`

**Incorrect Example:**

`Google Chromecast (3rd Generation) Media Streamer - Black` - Do not annotate the hyphens or the extra whitespaces here.

## Entity-Specific Examples

### PRODUCT

**Definition:** The main item being sold.

**Include:**

- Full product names.
- Model names that are part of the product.
- Products that include words that are directly related to the product. (E.g., `Men's` in Men's Boots, `Women's` in Women's Shirt, `Replacement` Replacement Battery) -> All of these are a part of the `PRODUCT`.
  - Do not use `FEATURE` for these words if this is the case.

**Exclude:**

- Generic references (e.g., “the product”, “item”)
- Brand names, unless they are clearly a part of the product. (e.g., “Nintendo Switch 2 System” - “Nintendo” is included in the product label).

**Descriptive Product Rule:**
Annotate the first or most descriptive mention only. If the same product is referred to multiple times using different wording, annotate only the most descriptive mention and ignore subsequent references. For example, when comparing “USB Charger” to “USB-C Charging Cable”, the latter (USB-C Charging Cable) should be the only product label.

**Examples:**

- “Apple EarPods Headphones” = “EarPods Headphones” -> `PRODUCT` - (Notice that “Apple” was excluded from the product label).
- “Quencher H2.0 Tumbler” -> `PRODUCT`
- “Nintendo Switch 2 System” -> `PRODUCT` - (An example where the brand name is part of the product).

---

### BRAND

**Definition:** The manufacturer, brand, or company responsible for producing the product. This does not include the retailer (e.g., Amazon).

**Include:**

- Manufacturer names.
- Brand names that are explicitly mentioned.

**Exclude:**

- Retailers, unless they are also the brand.
- Brand names that are in compatibility lists. (E.g., USB Charger for Sony PlayStation 5 Controller) Label that as `FEATURE` instead.

**Examples:**

- “Samsung” -> `BRAND`
- “Sony” -> `BRAND`
- USB Charger for `Sony PlayStation 5 Controller` -> `FEATURE`

---

### PRICE

**Definition:** The price of the product.

**Include:**

- Prices with currency symbols.
- Spelt-out prices.
- Discounted prices.

**Exclude:**

- Percentages (15% off)
- Implied prices or calculated values
- Quantity-based promotions (2 for $4 -> annotate `$4` only)

**Examples:**

- “$29.99” -> `PRICE`
- “USD 130” -> `PRICE`
- “Twenty ninety-nine” -> `PRICE`

---

### FEATURE

**Definition:** A product attribute, feature, or specification, such as functional characteristics (e.g., Wi-Fi, AI-powered, etc.), that defines its key features.

**Include:**

- Material, capacity, compatibility.
- Brand names that act as compatibility parts.
- Technical specs that are clearly descriptive. (No marketing claims).
- Product model names that are NOT explicitly a part of the product. E.g. "USB Charger for Samsung Galaxy S25, S25+, S25 Ultra, S25 Edge, S25 FE". The `Product` is the charger, not the phone models.

**Exclude:**

- Marketing language without concrete meaning, such as “20% more efficient”.

**Examples:**

- “128GB storage” -> `FEATURE`
- “Wi-Fi 6E” -> `FEATURE`

---

### COLOR

**Definition:** The color of the product, as specified by the description.

**Include:**

- The name of the specific color. This includes:
  - Single colors (Black, White)
  - Compound colors (Titanium Grey, Midnight Blue)
  - Brand colors (E.g., Tiffany Blue, Pantone 2685C)

**Exclude:**

- Materials, unless clearly used as color. For example, “titanium frame” would be a `FEATURE`, not a `COLOR`!
- Metaphorical descriptions, such as “ocean-inspired hues”.

**Multi-Word Color Rule:**
If a multi-word phrase clearly represents a single color option, annotate it as one COLOR span. Be sure to annotate complete colors separately from each other.

**Examples:**

- “Rose Gold” -> `COLOR`
- “Black” -> `COLOR`

---

### SIZE

**Definition:** The explicit, measurable dimensions or capacity of a product.

**Include:**

- Dimensions (E.g., 10 x 12cm, 12 inches)
- Capacity (E.g., 500ml, 2L)
- Apparel sizes (E.g., Size 10, Small)
- Range of sizes/volumes (E.g., 5 - 6 Gallons). The hypehen is allowed in the span in this case.

**Exclude:**

- Size claims (typically used as marketing), such as “ultra compact”.
- Vague size descriptors, such as “small” and “large,” unless part of a standardized size, such as apparel sizes.

**Examples:**

- “15 x 20 Inch” -> `SIZE`
- “Extra-Large” or  -> `FEATURE`
- “XL” -> `FEATURE` (if not standardized), “XL” -> `SIZE` (if standardized, such as apparel sizes)
- “Large enough for families” -> Do not annotate

## Confidence Field

Each data point must include a confidence label. This will be used for evaluation and audit.

- `High` - Clear entity, no ambiguity.
- `Medium` - Minor uncertainty, guidelines still apply.
- `Low` - Ambiguous case or borderline decision.

If you cannot annotate the entire data point at all, label the confidence as `Low` and do not annotate. Optionally, you may add a comment to explain the reasoning behind your confidence level or add any notes.

## Comments Box

The comments box can be used to write down notes or anything unusual/confusing. However, if the confidence level is either `Medium` or `Low`, comments are **strongly recommended** to ensure any ambiguities can be resolved in the future.

## Ambiguity Rules

1. Do not infer missing information, and certainly do not “guess”.
2. Annotate only what is explicitly stated in these guidelines.
3. Mark confidence as `Low` if unsure.

### Misspellings

- Annotate as written, even if the word appears misspelled.
- Annotate misspelled words if they **clearly** represent an entity.
- If the misspelling is very minor (E.g., "Shoe" instead of "Shoes" for a pair of shoes), annotate as normal.
- Mark confidence as `Low` for any severe misspellings. (E.g., "Balk" instead of "Black".)

### Conflict Resolution and Overlapping Labels

Spans may have multiple entities under certain conditions. It is generally advised to avoid overlapping entities too often to keep annotations clean.

E.g. “Men’s Hellcat 8” Cm Boot". The size is in the middle of the product name, which calls for overlapping entities. This is a case where using a `PRODUCT` label, as well as an overlapping `SIZE` label, would be suggested.

The only spans that are allowed to overlap with each other are:

- `PRODUCT` + `COLOR` (e.g., “Sony Dualsense Purple Controller")
- `PRODUCT` + `SIZE` (e.g., “Men’s Hellcat 8” Cm Boot")

Do **not** overlap:

- `PRODUCT` and `FEATURE` or vice versa UNLESS the `FEATURE` span is a gender (e.g., "Men's," "Women")
- `PRODUCT` and `BRAND` or vice versa.
- `BRAND` and `FEATURE` or vice versa.

If a span itself could fit multiple labels:

1. Prioritize `PRODUCT` first
2. Then `BRAND`
3. Then `FEATURE`

If still unclear, mark confidence as `Low` and do not annotate.

### Common Ambiguous Cases

#### Gendered Clothing

For clothes, the "Men's," "Women's," and "Unisex" portions are important descriptors that should be included in a `FEATURE` span. If needed, this may overlap with a `PRODUCT` span.

#### Brand vs Product Name Overlap

- “Apple Watch” -> `PRODUCT`
- “Apple” -> `BRAND`

#### Marketing terms

- “Best-in-class performance” -> Do not annotate

#### Bundles

- Annotate each product separately if clearly listed. E.g., `Android 15 Tablet` 30GB RAM 128GB ROM 1TB TF, 2025 Electronics Tablets 10.1 Inch 8000mAh with `Keyboard Mouse`, 2.0GHz, 5G WiFi, BT 5.0, GMS Certified, Incell Display, Gemini AI - Rose Gold/Pink

#### Accessories

- For replacement or accessory products, label the physical item as `PRODUCT`.
- Compatibility lists, part numbers, and replacement indicators are `FEATURE`s.

#### Packs and Multiple Items

- If there is a number for the amount of items (3-pack, 2-piece set), label this as a `FEATURE`. (E.g., Vacmaster 5 - 6 Gallon Standard Dust Bag, `3 Pack`, VDBS 10.99) -> `3 Pack` is labeled as a `FEATURE`.
