import os
import xml.etree.ElementTree as ET


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')
SUB_XML_DIR = os.path.join(OUTPUT_DIR, 'sub_xmls')
XML_FILE = os.path.join(OUTPUT_DIR, 'sales.xml')


def create_subxmls_by_state(xml_file, output_dir):
    try:

        os.makedirs(output_dir, exist_ok=True)


        tree = ET.parse(xml_file)
        root = tree.getroot()


        state_records = {}


        for record in root.findall('Record'):
            state = record.find('State').text if record.find('State') is not None else 'Unknown'


            if state not in state_records:
                state_records[state] = []
            state_records[state].append(record)


        for state, records in state_records.items():

            state_root = ET.Element('SalesData')
            state_root.extend(records)


            state_filename = f"{state.replace(' ', '_')}.xml"
            state_file_path = os.path.join(output_dir, state_filename)


            state_tree = ET.ElementTree(state_root)
            with open(state_file_path, mode='wb') as f:
                state_tree.write(f, encoding='utf-8', xml_declaration=True)

            print(f"Sub-XML criado para o estado: {state} -> {state_file_path}")

        print("Todos os sub-XMLs foram gerados com sucesso!")

    except Exception as e:
        print(f"Erro ao criar sub-XMLs: {e}")


if __name__ == "__main__":
    create_subxmls_by_state(XML_FILE, SUB_XML_DIR)
