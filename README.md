# E-Commerce NER Project

<img src="img/examples/example_1.png" alt="Example" width="50%">

This project provides a standardized dataset of annotated keywords for e-commerce, designed to improve search engine accuracy and product discoverability.

The dataset comprises **842 spans**, **6 entity classes**, and **150 total data points** derived from a publicly available Amazon dataset.

## Taxonomy & Schema

The entity classes were chosen based on the following strategy:

1. **Complexity Management:** I utilized **150 data points** across **6 unique categories**. Given the small dataset size, I limited the number of entity classes to reduce early-stage complexity. New classes can be easily implemented as the project expands.
2. **Domain Relevance:** For e-commerce, `PRODUCT`, `BRAND`, and `PRICE` labels are essential.
3. **Descriptor Specificity:** The remaining three classes, `SIZE`, `COLOR`, and `FEATURE`, were chosen for their specific descriptive roles. SIZE and COLOR are highly specific, while FEATURE serves as a broad "catch-all" for product specifications. FEATURE is designed to be subdivided into more granular classes in future iterations.

### Entity Classes

| Entity | Definition | Examples | Notes |
| --- | --- | --- | --- |
| `PRODUCT` | The main item being sold. | “Nintendo Switch 2 System”, “Samsung Galaxy S25 Ultra” | Include model names if part of the product. |
| `BRAND` | Manufacturer or brand. | “Sony”, “Apple” | Do not include retailer names unless they are the brand. |
| `PRICE` | Monetary Value. | “$29.99”, “USD 120”, “Thirty-nine dollars and ninety-nine cents” | Include numeric and spelled-out versions of prices. |
| `FEATURE` | Product characteristic or specification. | “128GB storage”, “water-resistant” | Do not annotate marketing phrases such as “Top-rated product”. |
| `COLOR` | The color of the product. | “Champagne White”, “black” | Include the entire description of the color. E.g., include “Champagne” in “Champagne White” |
| `SIZE` | The size of the product. | “12x20 inch”, “Size 10” | Do not annotate size claims. E.g., “Compact size”. |

## Methodology & Tooling

The full derived dataset is large, so the raw files are omitted from this public repository. To use the scripts, download the "amazon_products.csv" file from [Kaggle](https://www.kaggle.com/datasets/asaniczka/amazon-products-dataset-2023-1-4m-products?select=amazon_products.csv) and place it in the `data/raw` folder. Special thanks to asaniczka on Kaggle for the dataset!

Tools Used:

- Label Studio (Annotation)
- Git (Version Control)
- XML (Configuration)
- Python 3.13.1 (Pandas, Seaborn, Matplotlib)

### Workflow

1. **Preprocessing:** Data is cleaned using `. I used a stratified sampling strategy to collect 25 samples across 6 categories (150 total points).

2. **Labeling:** Data was imported into Label Studio and annotated using the schema in `label_studio_labeling_code.xml`.

3. **Analysis:** Post-labeling, statistics were generated using `scripts/data_analysis.py`.

4. **Export:** The final labeled dataset is saved as a JSON file: `data/labeled/amazon_products_labeled.json`.

## Annotation Guidelines & Edge Cases

Detailed guidelines are available in [PDF](docs/labeling_guide.pdf) and [Markdown](docs/labeling_guide.md) formats. These include ambiguity rules, confidence ratings, and comment sections for every data point.

An example of the [labeling guide](docs/labeling_guide.pdf), featuring rules for span-selection.
![Span Selection Rules](img/span-selection-rules.png)

### Handling Ambiguity

Ambiguity is handled using very detailed guidelines and a confidence rating. If a span is too ambiguous or unclear, the data point is rated with low confidence.

- **Misspellings:** Annotate as written, even if the word appears misspelled.
- **Overlapping Labels:** The only spans that are allowed to overlap with each other are:
  - PRODUCT + COLOR (e.g., “Sony Dualsense Purple Controller")
  - PRODUCT + SIZE (e.g., “Men’s Hellcat 8” Cm Boot")
  - PRODUCT + FEATURE or vice versa ONLY IF the FEATURE span is a gender (e.g., "Men's," "Women")
- **Handling conflicts:** In the guidelines, I have provided a priority rule to prevent conflicts. This rule states that "If a span itself could fit multiple labels: Prioritize `PRODUCT` first, Then `BRAND`, Then `FEATURE`"

### Prominent Edge Cases

| Label | Issue | Proposed Solution | Final Result |
| --- | --- | --- | --- |
| Census 32" Softside Checked 8 Wheel Spinner, Grey Skin 134.99 | Overlapping label uncertainty. | Clarified overlapping rules in guidelines. | ![edge case 1](img/edge_cases/edge_case_1.png) |
| Men's Roller-Oil Rowdy 38.0 | Obscure brand/material terminology. | Marked as Low Confidence; added research notes. | ![edge case 2](img/edge_cases/edge_case_2.png) |
| Cable Guys - Batman Gaming Accessories Holder & Phone Holder for Most Controller (Xbox, Play Station, Nintendo Switch) & Phone 38.82 | Brand names unrelated to the item. | Created a rule: unrelated brands = `FEATURE`. | ![edge case 3](img/edge_cases/edge_case_3.png) |
| Precision Rings Aim Assist Motion Target Control Controller Rings for PS5, PS4, Xbox Series X/S, Xbox One X/S, Xbox 360, Rapoo,Switch Pro,Razer Wolverine V2(2red2green) 8.49 | Quantity mixed with color. | Updated overlapping rules to handle hybrid spans. | ![edge case 4](img/edge_cases/edge_case_4.png) |

## Exploratory Data Analysis (EDA)

<img src="img/plots/ner_distribution.png" alt="NER Distribution" width="50%">

**Total Datapoints:** 150 | **Total Annotations:** 842

| Entity Type | Count | % of Total | Avg. Span Length |
| --- | --- | --- | --- |
| **FEATURE** | 417 | 49.52 | 8.76 |
| **PRODUCT** | 150 | 17.8 | 31.61 |
| **PRICE** | 150 | 17.81 | 4.87 |
| **SIZE** | 60 | 7.13 | 5.90 |
| **COLOR** | 44 | 5.23 | 6.20 |
| **BRAND** | 21 | 2.49 | 8.05 |

## Optimization Roadmap

- **Script Efficiency:** Refactor `data_cleaning.py` to be more modular. Implement chunking to efficiently load the entire 1.4M row dataset and improve the stratified sampling logic.
- **Class Imbalance:** Address the over-representation of `PRODUCT` vs. `BRAND` using oversampling or targeted data collection before model training.

## Dataset & Data Deliverable

[Final labeled JSON file](data/labeled/amazon_products_labeled.json)

<details>
<summary>Click to view a sample of the JSON file</summary>

```json
  {
    "id": 1,
    "annotations": [
      {
        "id": 17,
        "completed_by": 1,
        "result": [
          {
            "value": {
              "start": 0,
              "end": 8,
              "text": "Suitcase",
              "labels": [
                "PRODUCT"
              ]
            },
            "id": "dDK5ReL4mJ",
            "from_name": "label",
            "to_name": "text",
            "type": "labels",
            "origin": "manual"
          },
          {
            "value": {
              "start": 10,
              "end": 15,
              "text": "Peony",
              "labels": [
                "COLOR"
              ]
            },
            "id": "KlBirH940b",
            "from_name": "label",
            "to_name": "text",
            "type": "labels",
            "origin": "manual"
          },
          {
            "value": {
              "start": 17,
              "end": 19,
              "text": "XL",
              "labels": [
                "FEATURE"
              ]
            },
            "id": "JyJ9B1OLtw",
            "from_name": "label",
            "to_name": "text",
            "type": "labels",
            "origin": "manual"
          },
          {
            "value": {
              "start": 21,
              "end": 26,
              "text": "75 cm",
              "labels": [
                "SIZE"
              ]
            },
            "id": "IsmOVC0ARu",
            "from_name": "label",
            "to_name": "text",
            "type": "labels",
            "origin": "manual"
          },
          {
            "value": {
              "start": 27,
              "end": 31,
              "text": "94 L",
              "labels": [
                "SIZE"
              ]
            },
            "id": "UoY5dySi3d",
            "from_name": "label",
            "to_name": "text",
            "type": "labels",
            "origin": "manual"
          },
          {
            "value": {
              "start": 33,
              "end": 39,
              "text": "500.35",
              "labels": [
                "PRICE"
              ]
            },
            "id": "sHnL6g7256",
            "from_name": "label",
            "to_name": "text",
            "type": "labels",
            "origin": "manual"
          },
          {
            "value": {
              "choices": [
                "High"
              ]
            },
            "id": "9PRGrx6Aps",
            "from_name": "confidence",
            "to_name": "text",
            "type": "choices",
            "origin": "manual"
          },
          {
            "value": {
              "text": [
                "The \"XL\" is not a standardized size for suitcases, so it is a feature instead."
              ]
            },
            "id": "tJJbBjly1f",
            "from_name": "comments",
            "to_name": "text",
            "type": "textarea",
            "origin": "manual"
          }
        ],
        "was_cancelled": false,
        "ground_truth": false,
        "created_at": "2026-01-09T06:19:10.043483Z",
        "updated_at": "2026-01-21T07:41:45.578239Z",
        "draft_created_at": "2026-01-09T06:18:56.588503Z",
        "lead_time": 217.67700000000002,
        "prediction": {},
        "result_count": 8,
        "unique_id": "5cfeca67-6621-446a-9aa3-75b8307eb2f3",
        "import_id": null,
        "last_action": null,
        "bulk_created": false,
        "task": 1,
        "project": 4,
        "updated_by": 1,
        "parent_prediction": null,
        "parent_annotation": null,
        "last_created_by": null
      }
    ]
```
</details>
