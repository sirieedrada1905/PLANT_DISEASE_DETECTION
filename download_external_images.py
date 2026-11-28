
from pathlib import Path
from icrawler.builtin import BingImageCrawler

OUTPUT_DIR = Path("external_test")

SEARCHES = {
    "Pepper__bell___Bacterial_spot": "bell pepper bacterial spot leaf disease",
    "Pepper__bell___healthy": "healthy bell pepper plant leaves",

    "Potato___Early_blight": "potato early blight leaf symptoms",
    "Potato___Late_blight": "potato late blight leaf symptoms",
    "Potato___healthy": "healthy potato plant leaves",

    "Tomato_Bacterial_spot": "tomato bacterial spot leaf disease",
    "Tomato_Early_blight": "tomato early blight leaf symptoms",
    "Tomato_Late_blight": "tomato late blight leaf symptoms",
    "Tomato_Leaf_Mold": "tomato leaf mold disease symptoms",
    "Tomato_Septoria_leaf_spot": "tomato septoria leaf spot symptoms",
    "Tomato_Spider_mites_Two_spotted_spider_mite": "tomato two spotted spider mite leaf damage",
    "Tomato__Target_Spot": "tomato target spot leaf disease",
    "Tomato__Tomato_YellowLeaf__Curl_Virus": "tomato yellow leaf curl virus symptoms",
    "Tomato__Tomato_mosaic_virus": "tomato mosaic virus leaf symptoms",
    "Tomato_healthy": "healthy tomato plant leaves"
}

for class_name, query in SEARCHES.items():

    folder = OUTPUT_DIR / class_name
    folder.mkdir(parents=True, exist_ok=True)

    print(f"\nDownloading: {class_name}")

    crawler = BingImageCrawler(
        storage={"root_dir": str(folder)}
    )

    crawler.crawl(
        keyword=query,
        max_num=10,
        min_size=(250, 250)
    )

    print(f"Finished: {class_name}")

print("\nExternal image collection completed!")
