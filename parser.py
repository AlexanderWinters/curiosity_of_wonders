from lxml import etree

# Load TEI XML
tree = etree.parse('your_file.xml')
root = tree.getroot()

# Extract content using XPath
title = root.xpath('//tei:title', namespaces={'tei': 'http://www.tei-c.org/ns/1.0'})[0].text
body = root.xpath('//tei:body', namespaces={'tei': 'http://www.tei-c.org/ns/1.0'})[0]
