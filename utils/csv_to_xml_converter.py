import os
import csv
import xml.etree.ElementTree as ET


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')


CSV_FILE = os.path.join(DATA_DIR, 'sales.csv')
XML_FILE = os.path.join(OUTPUT_DIR, 'sales.xml')


def convert_numeric_values(value):

    if value:
        value = value.replace(',', '.')
    return value

def csv_to_xml(csv_file, xml_file):
    try:

        with open(csv_file, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter=';')
            rows = list(reader)


        root = ET.Element('SalesData')

        for row in rows:

            record = ET.SubElement(root, 'Record')
            for key, value in row.items():

                value = convert_numeric_values(value)

                child = ET.SubElement(record, key.replace(" ", "_"))
                child.text = value.strip()


        def indent(elem, level=0):
            i = "\n" + "  " * level
            if len(elem):
                if not elem.text or not elem.text.strip():
                    elem.text = i + "  "
                for child in elem:
                    indent(child, level + 1)
                if not elem.tail or not elem.tail.strip():
                    elem.tail = i
            else:
                if level and (not elem.tail or not elem.tail.strip()):
                    elem.tail = i


        indent(root)


        tree = ET.ElementTree(root)


        os.makedirs(os.path.dirname(xml_file), exist_ok=True)
        with open(xml_file, mode='wb') as f:
            tree.write(f, encoding='utf-8', xml_declaration=True)

        print(f"Ficheiro XML gerado com sucesso: {xml_file}")

    except Exception as e:
        print(f"Erro ao converter CSV para XML: {e}")


if __name__ == "__main__":
    csv_to_xml(CSV_FILE, XML_FILE)
