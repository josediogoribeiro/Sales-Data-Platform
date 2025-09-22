import os
import xmlschema


OUTPUT_DIR = '../output'
XSD_FILE_PATH = os.path.join(OUTPUT_DIR, 'sales.xsd')
XML_FILE_PATH = os.path.join(OUTPUT_DIR, 'sales.xml')

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)


xsd_content = '''<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema" elementFormDefault="qualified">

  <!-- Elemento raiz -->
  <xs:element name="SalesData">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="Record" maxOccurs="unbounded" minOccurs="1">
          <xs:complexType>
            <xs:sequence>
              <xs:element name="Row_ID" type="xs:int"/>
              <xs:element name="Order_ID" type="xs:string"/>
              <xs:element name="Order_Date" type="xs:string"/> <!-- Data no formato dd/mm/aaaa -->
              <xs:element name="Ship_Date" type="xs:string"/> <!-- Data no formato dd/mm/aaaa -->
              <xs:element name="Ship_Mode" type="xs:string"/>
              <xs:element name="Customer_ID" type="xs:string"/>
              <xs:element name="Customer_Name" type="xs:string"/>
              <xs:element name="Segment" type="xs:string"/>
              <xs:element name="Country" type="xs:string"/>
              <xs:element name="City" type="xs:string"/>
              <xs:element name="State" type="xs:string"/>
              <xs:element name="Postal_Code" type="xs:int"/>
              <xs:element name="Region" type="xs:string"/>
              <xs:element name="Retail_Sales_People" type="xs:string"/>
              <xs:element name="Product_ID" type="xs:string"/>
              <xs:element name="Category" type="xs:string"/>
              <xs:element name="Sub-Category" type="xs:string"/>
              <xs:element name="Product_Name" type="xs:string"/>
              <xs:element name="Returned" type="xs:string"/>
              <xs:element name="Sales" type="xs:string"/> <!-- Valores com vírgula no formato xx,xx -->
              <xs:element name="Quantity" type="xs:int"/>
              <xs:element name="Discount" type="xs:decimal"/>
              <xs:element name="Profit" type="xs:string"/> <!-- Valores com vírgula no formato xx,xx -->
            </xs:sequence>
          </xs:complexType>
        </xs:element>
      </xs:sequence>
    </xs:complexType>
  </xs:element>

</xs:schema>
'''


with open(XSD_FILE_PATH, 'w', encoding='utf-8') as xsd_file:
    xsd_file.write(xsd_content)

print(f"Ficheiro XSD gerado em: {XSD_FILE_PATH}")


try:
    schema = xmlschema.XMLSchema(XSD_FILE_PATH)
    is_valid = schema.is_valid(XML_FILE_PATH)

    if is_valid:
        print("O XML é válido de acordo com o XSD.")
    else:
        print("O XML não é válido de acordo com o XSD.")
        for error in schema.iter_errors(XML_FILE_PATH):
            print(error)

except Exception as e:
    print(f"Erro ao validar o XML: {e}")
