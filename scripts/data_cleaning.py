import pandas as pd
from pathlib import Path

def main():
    # 0. Get paths
    script_dir = Path(__file__).resolve().parent 
    root = script_dir.parent
    
    data_path = root / "data"
    raw_data_path = data_path / "raw"
    clean_data_path = data_path / "processed"

    # Ensure the output directory exists
    clean_data_path.mkdir(parents=True, exist_ok=True)

    # 1. Load data
    csv_input = raw_data_path / "amazon_products.csv"
    if not csv_input.exists():
        print(f"Error: Could not find file at {csv_input}")
        return

    df = pd.read_csv(csv_input, nrows=50000)  # Loads 50k rows from the dataset.

    # 2. Define sampling parameters
    target_sample_size = 150
    num_categories = df['category_id'].nunique()  # Checks for amount of unique categories. Answer should be 6
    samples_per_category = target_sample_size // num_categories  # Answer should be 150 // 6 = 25

    # 3. Stratified Sampling
    stratified_sample = df.groupby('category_id').sample(
        n=samples_per_category,
        random_state=63,
        replace=False,
    )

    # 4. Cleaning
    text_data = pd.Series(data=stratified_sample['title'] + ' ' + stratified_sample['price'].astype(str), name='text') 
    text_series = text_data.str.encode('ascii', 'ignore').str.decode('ascii')
    text_series = text_series.sample(frac=1, random_state=22)

    # 5. Export data
    output_file = clean_data_path / "amazon_products_cleaned.csv"
    text_series.to_csv(output_file, index=False)
    print(f"Success! Processed {len(text_series)} rows.")
    print(f"File saved to: {output_file}")

if __name__ == "__main__":
    main()