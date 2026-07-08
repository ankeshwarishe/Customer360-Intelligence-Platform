from src.ai_integration.data_loader import GoldDataLoader

loader = GoldDataLoader()

loader.load_all()

print("=" * 60)

print("Gold Layer Loaded Successfully")

print("=" * 60)

for dataset in loader.list_loaded():

    df = loader.get(dataset)

    print(f"{dataset:<18} {df.shape}")

print("=" * 60)