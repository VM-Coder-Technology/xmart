"""This utility represents image downloader."""
import os

import requests


class ImageDownloader:
    """Class to download images from URLs."""

    def download_image(self, image_path: str, image_url: str) -> str:
        """Download image from the provided URL and return the local file path."""
        response = requests.get(image_url)
        if response.status_code == 200:
            os.makedirs(os.path.dirname(image_path), exist_ok=True)
            with open(image_path, "wb") as image_file:
                image_file.write(response.content)
            return image_path
        else:
            error_message = f"Failed to download image from URL: {image_url}"
            # You may handle the error message as per your requirement
            raise ValueError(error_message)
