import xml.etree.ElementTree as ET
import pandas as pd

def parse_apple_health_xml(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    records = []
    for record in root.findall("Record"):
        rec = {
            'type': record.attrib.get('type'),
            'unit': record.attrib.get('unit'),
            'value': record.attrib.get('value'),
            'start_date': record.attrib.get('startDate'),
            'end_date': record.attrib.get('endDate'),
            'source_name': record.attrib.get('sourceName'),
        }
        records.append(rec)

    df = pd.DataFrame(records)
    return df
