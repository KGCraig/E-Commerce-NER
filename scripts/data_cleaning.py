import pandas as pd

def main():
    # 1. Load data
    df = pd.read_csv('../data/raw/amazon_products.csv', nrows=50000)  # Loads 50k rows from the dataset.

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
    text_series.to_csv('../data/processed/amazon_products_cleaned.csv', index=False)
    print(f"Success! Processed {len(text_series)} rows.")

if __name__ == "__main__":
    main()