from pathlib import Path
from urllib.request import Request, urlopen
import shutil


ROOT = Path(__file__).resolve().parents[1]
TAXI_DIR = ROOT / "data" / "raw" / "taxi"

TAXI_URL_TEMPLATE = (
    "https://d37ci6vzurychx.cloudfront.net/trip-data/"
    "yellow_tripdata_2025-{month:02d}.parquet"
)

USER_AGENT = "Mozilla/5.0"


def download_file(url, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)

    # Skip if already downloaded
    if destination.exists() and destination.stat().st_size > 0:
        print(f"Skipping existing file: {destination.name}")
        return

    print(f"Downloading: {destination.name}")

    request = Request(
        url,
        headers={"User-Agent": USER_AGENT}
    )

    try:
        with urlopen(request, timeout=120) as response:
            with open(destination, "wb") as output:
                shutil.copyfileobj(response, output)

    except Exception:
        # Remove incomplete file if download fails
        if destination.exists():
            destination.unlink()

        raise


def main():
    TAXI_DIR.mkdir(parents=True, exist_ok=True)

    for month in range(1, 13):

        filename = f"yellow_tripdata_2025-{month:02d}.parquet"

        url = TAXI_URL_TEMPLATE.format(month=month)

        destination = TAXI_DIR / filename

        download_file(url, destination)

    # Check that all 12 files exist
    downloaded_files = list(
        TAXI_DIR.glob("yellow_tripdata_2025-*.parquet")
    )

    print(f"\nDownloaded taxi files: {len(downloaded_files)}/12")

    if len(downloaded_files) != 12:
        raise RuntimeError(
            "Taxi data download incomplete. Expected 12 files."
        )

    print("All 2025 NYC Yellow Taxi data downloaded successfully.")


if __name__ == "__main__":
    main()