# 1688 Scraper MVP

An OpenClaw Skill designed to search for products on 1688.com and download images/details. Built with MVP principles for speed and direct execution.

## Features

- **Direct Search**: Input a keyword and the scraper finds the top products.
- **Image Downloader**: Automatically downloads product images to your local machine.
- **Detail Extraction**: Saves product descriptions and links.
- **Playwright Powered**: Uses advanced browser automation to navigate 1688.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/USER/1688.git
    cd 1688
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    playwright install chromium
    ```

## Usage (OpenClaw)

Once installed in OpenClaw, you can trigger it with:
> "去1688搜索猫咪玩具，下载前10个商品图片和详情，保存到桌面"

## License

MIT
