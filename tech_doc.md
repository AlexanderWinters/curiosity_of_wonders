TEI XML to Web: Technical Documentation
1. Tech Stack

    
      Parsing
      Python 3.8+
      Scripting, automation
    
    
      XML Processing
      lxml, BeautifulSoup
      Parse and manipulate TEI XML
    
    
      XSLT Transformation
      lxml, xsltproc
      Transform TEI XML to HTML
    
    
      JSON (optional)
      json, xmltodict
      Convert TEI XML to JSON
    
    
      Web Display
      HTML/CSS/JS
      Render content in a browser



2. Workflow Overview

Parse TEI XML with Python.
Transform to HTML using XSLT.
(Optional) Convert to JSON for dynamic web apps.
Display in a browser.

3. Step-by-Step Implementation
3.1. Setup Environment
```bash
pip install lxml beautifulsoup4 xmltodict
```
3.2. Parse TEI XML with Python
```python
from lxml import etree

# Load TEI XML
tree = etree.parse('document.xml')
root = tree.getroot()

# Example: Extract title and body
title = root.xpath('//tei:title', namespaces={'tei': 'http://www.tei-c.org/ns/1.0'})[0].text
body = root.xpath('//tei:body', namespaces={'tei': 'http://www.tei-c.org/ns/1.0'})[0]
print(f"Title: {title}")
```
3.3. Transform TEI to HTML with XSLT
3.3.1. Create an XSLT Stylesheet (tei_to_html.xsl)
```xml
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:tei="http://www.tei-c.org/ns/1.0">
  <xsl:template match="/">
    <html>
      <head>
        <title><xsl:value-of select="//tei:title"/></title>
      </head>
      <body>
        <h1><xsl:value-of select="//tei:title"/></h1>
        <div class="body"><xsl:copy-of select="//tei:body"/></div>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
```
3.3.2. Apply XSLT with Python
```python
from lxml import etree

# Load XSLT
xslt = etree.parse('tei_to_html.xsl')
transform = etree.XSLT(xslt)

# Apply transformation
html = transform(tree)
with open('output.html', 'wb') as f:
    f.write(etree.tostring(html, pretty_print=True))
```
3.4. (Optional) Convert TEI to JSON
```python
import json
import xmltodict

with open('document.xml', 'r') as f:
    xml = f.read()
    data = xmltodict.parse(xml)

with open('output.json', 'w') as f:
    json.dump(data, f, indent=2)
```
4. Displaying the Output

Open output.html in a browser.
For JSON, use a frontend framework (React, Vue) to fetch and render.

5. Best Practices

Namespace Handling: Always declare TEI namespaces in XPath and XSLT.
Error Handling: Use try/except blocks for file operations.
Modularity: Split code into functions for parsing, transforming, and saving.
Testing: Test with sample TEI files before processing large batches.

6. Example Project Structure
```
/tei_project
  ├── input/
  │   └── document.xml
  ├── xslt/
  │   └── tei_to_html.xsl
  ├── scripts/
  │   └── transform.py
  ├── output/
  │   ├── output.html
  │   └── output.json
  └── README.md
```

7. Next Steps

- Customize XSLT for your TEI schema.
- Batch Processing: Loop over multiple TEI files.
- Styling: Add CSS to output.html.


