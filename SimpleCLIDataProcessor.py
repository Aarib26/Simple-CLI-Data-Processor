import requests
import json
import argparse
import logging


def fetch_data(api_url):
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        logging.error(f"HTTP error occurred: {http_err}")
    except Exception as err:
        logging.error(f"Other error occurred: {err}")
    return None


def save_data_to_file(data, file_path):
    try:
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)
            logging.info(f"Data successfully saved to {file_path}")
    except Exception as err:
        logging.error(f"Failed to save data: {err}")


def parse_arguments():
    parser = argparse.ArgumentParser(description='CLI Data Processor')
    parser.add_argument('--api_url', type=str, required=True, help='API URL to fetch data from')
    parser.add_argument('--file_path', type=str, required=True, help='Path to save JSON data')
    return parser.parse_args()


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

if __name__ == '__main__':
    args = parse_arguments()
    logging.info("Started fetching data...")
    data = fetch_data(args.api_url)

    if data:
        save_data_to_file(data, args.file_path)
    else:
        logging.warning("No data received from API.")
