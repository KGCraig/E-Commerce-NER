import json
from pathlib import Path
from collections import Counter
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from utils import get_label_colors


def main():
    # 1. Set up Paths
    script_dir = Path(__file__).resolve().parent
    root = script_dir.parent

    data_path = root / "data" / "labeled"
    output_path = root / "img" / "plots"

    output_path.mkdir(
        parents=True, exist_ok=True
    )  # Creates the output folder if it doesn't already exist

    # 2. Load Label Studio JSON
    labeled_file = data_path / "amazon_products_labeled.json"

    if not labeled_file.exists():
        print(f"Error: Could not find {labeled_file}")
        return

    with labeled_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # 3. Extract labels
    all_labels = []
    text_label_pairs = []
    all_choices = []
    all_comments = []

    for entry in data:
        task_id = entry.get("id", "N/A")  # The ID for the whole Amazon product row

        for annotation in entry.get("annotations", []):
            annotation_id = annotation.get(
                "id", "N/A"
            )  # The ID for this specific labeling session

            for result in annotation.get("result", []):
                result_type = result.get("type")

                if result_type == "labels":
                    # results['value']['labels'] is a list (usually one label per span)
                    text = result["value"].get("text", "N/A")
                    labels = result["value"].get("labels", [])
                    all_labels.extend(labels)
                    for label in labels:
                        text_label_pairs.append((text, label))

                elif result_type == "choices":
                    choices = result["value"].get("choices", [])
                    all_choices.extend(choices)

                elif result_type == "textarea":
                    comments = result["value"].get("text", [])

                    for comment in comments:
                        all_comments.append(
                            {
                                "task_id": task_id,
                                "annotation_id": annotation_id,
                                "comment": comment,
                            }
                        )

    # 3.5 Printing Analytics
    total_annotations = len(all_labels)
    print("Total annotations:", total_annotations)

    df_len = pd.DataFrame(text_label_pairs, columns=["Text", "Entity"])
    avg_chars = df_len["Text"].str.len().mean()
    avg_words = df_len["Text"].str.split().str.len().mean()

    # Average length of words per entity
    avg_len_by_entity = df_len.groupby(["Entity"])["Text"].apply(
        lambda x: f"{x.str.len().mean():.2f}"
    )

    print(f"Average Characters: {avg_chars:.2f}")
    print(f"Average Words: {avg_words:.2f}")
    print(f"Average length of words per entity: {avg_len_by_entity}")

    # Detecting whitespace in spans
    for text in text_label_pairs:
        if text[0] != text[0].strip():
            print(f"Found whitespace for span: {text[0]}")

    # 4. Creating DataFrame in Pandas for plotting
    label_counts = Counter(all_labels)
    df_labels = pd.DataFrame(label_counts.items(), columns=["Entity", "Count"])
    df_labels = df_labels.sort_values("Count", ascending=False)

    # Calculating percentages and average length
    df_labels["Percent_of_Total"] = round(
        df_labels["Count"] / total_annotations * 100, 2
    )

    print(df_labels)

    # 5. Plotting with Seaborn and MatPlotLib
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(10, 6))

    xml_path = root / "label_studio_labeling_code.xml"
    custom_palette = get_label_colors(xml_path, default_palette="magma")

    plot = sns.barplot(
        data=df_labels,
        y="Count",
        x="Entity",
        palette=custom_palette,
        hue="Entity",
        legend=False,
    )

    for container in plot.containers:
        plot.bar_label(container, padding=3)

    plt.title("Distribution of NER Entity Classes", fontsize=15)

    plt.ylabel("Number of Annotations")
    plt.xlabel("Entity Class")

    plt.tight_layout()

    plot_filename = output_path / "ner_distribution.png"
    plt.savefig(plot_filename, dpi=300, bbox_inches="tight")
    print(f"Success! Plot saved to: {plot_filename}")

    plt.show()


if __name__ == "__main__":
    main()
