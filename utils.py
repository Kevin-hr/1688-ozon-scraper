import re

def clean_title(title):
    """
    Remove marketing keywords common in 1688 to comply with Ozon naming standards.
    """
    stopwords = [r'爆款', r'厂家直销', r'一件代发', r'现货', r'批发', r'新款', r'热销', r'202[0-9]']
    cleaned = title
    for word in stopwords:
        cleaned = re.sub(word, '', cleaned)
    return cleaned.strip()

def convert_to_mm(value_str):
    """
    Converts Dimension string (e.g., '10cm') to integer mm.
    """
    if not value_str: return 0
    match = re.search(r'(\d+\.?\d*)', value_str)
    if not match: return 0
    val = float(match.group(1))
    if 'cm' in value_str.lower() or '厘米' in value_str:
        return int(val * 10)
    return int(val)

def convert_to_g(value_str):
    """
    Converts Weight string (e.g., '1.5kg') to integer grams.
    """
    if not value_str: return 0
    match = re.search(r'(\d+\.?\d*)', value_str)
    if not match: return 0
    val = float(match.group(1))
    if 'kg' in value_str.lower() or '公斤' in value_str or '千克' in value_str:
        return int(val * 1000)
    return int(val)
