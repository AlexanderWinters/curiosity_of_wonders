#!/usr/bin/env python3
# tei_to_web.py
# Batch-process TEI XML files to HTML (XSLT) and/or JSON.
# Usage: python tei_to_web.py --input input_dir --output output_dir [--json]

import os
import argparse
import logging
from lxml import etree
import xmltodict
import json

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# TEI namespace
TEI_NS = {'tei': 'http://www.tei-c.org/ns/1.0'}

def parse_tei(filepath):
    """Parse TEI XML file and return lxml tree."""
    try:
        tree = etree.parse(filepath)
        logger.info(f"Parsed {filepath}")
        return tree
    except Exception as e:
        logger.error(f"Failed to parse {filepath}: {e}")
        return None

def transform_to_html(tree, xslt_path):
    """Transform TEI XML to HTML using XSLT."""
    try:
        xslt = etree.parse(xslt_path)
        transform = etree.XSLT(xslt)
        html = transform(tree)
        return html
    except Exception as e:
        logger.error(f"XSLT transformation failed: {e}")
        return None

def save_html(html, output_path):
    """Save HTML to file."""
    try:
        with open(output_path, 'wb') as f:
            f.write(etree.tostring(html, pretty_print=True))
        logger.info(f"Saved HTML to {output_path}")
    except Exception as e:
        logger.error(f"Failed to save HTML to {output_path}: {e}")

def convert_to_json(tree, output_path):
    """Convert TEI XML to JSON."""
    try:
        xml_str = etree.tostring(tree, encoding='utf-8').decode('utf-8')
        data = xmltodict.parse(xml_str)
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=2)
        logger.info(f"Saved JSON to {output_path}")
    except Exception as e:
        logger.error(f"Failed to save JSON to {output_path}: {e}")

def process_file(input_path, output_dir, xslt_path, to_json=False):
    """Process a single TEI file."""
    basename = os.path.splitext(os.path.basename(input_path))[0]
    tree = parse_tei(input_path)
    if tree is None:
        return

    # Transform to HTML
    html = transform_to_html(tree, xslt_path)
    if html is not None:
        html_path = os.path.join(output_dir, f"{basename}.html")
        save_html(html, html_path)

    # Optionally convert to JSON
    if to_json:
        json_path = os.path.join(output_dir, f"{basename}.json")
        convert_to_json(tree, json_path)

def batch_process(input_dir, output_dir, xslt_path, to_json=False):
    """Batch process all TEI files in input_dir."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for filename in os.listdir(input_dir):
        if filename.endswith('.xml'):
            input_path = os.path.join(input_dir, filename)
            process_file(input_path, output_dir, xslt_path, to_json)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Batch-process TEI XML files to HTML/JSON.')
    parser.add_argument('--input', required=True, help='Input directory containing TEI XML files')
    parser.add_argument('--output', required=True, help='Output directory for HTML/JSON files')
    parser.add_argument('--xslt', default='tei_to_html.xsl', help='Path to XSLT stylesheet')
    parser.add_argument('--json', action='store_true', help='Also output JSON files')
    args = parser.parse_args()

    batch_process(args.input, args.output, args.xslt, args.json)
