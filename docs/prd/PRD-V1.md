# PRD-V1: Ozon-Ready 1688 Scraper

## 1. Project Overview
A professional web scraper designed to extract product data from 1688.com and format it specifically for listing on Ozon Global.

## 2. Core User Stories

### US-01: Ozon-Ready Data Extraction
**Goal**: Scrape all fields required for an Ozon product card.
- **Fields**: Vendor SKU, Title, Price, Original Price, Weight (g), Dimensions (L/W/H in mm), Main Image, Gallery Images, Description (HTML), and Attributes.
- **Source**: 1688.com details page and search results.

### US-02: Measurement Unit Transformation
**Goal**: Automatically convert 1688 units to Ozon standards.
- **Weight**: Convert KG to G if necessary.
- **Dimensions**: Convert CM to MM.
- **Normalization**: Remove promotional Chinese keywords from titles.

## 3. Technical Requirements
- **Framework**: Playwright (Python).
- **Format**: Output to structured JSON/CSV for easy upload/ERP integration.
- **Storage**: Organized folders for images by product ID.

## 4. Success Criteria
- Successful extraction of logistics data.
- Automated cleanup of titles.
- Images saved in high resolution.
