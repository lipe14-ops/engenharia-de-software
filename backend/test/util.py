from lxml import etree

def comparar_xml(xml1: str, xml2: str) -> bool:

    def parse(xml_str):
        parser = etree.XMLParser(remove_blank_text=True)
        return etree.fromstring(xml_str.encode("utf-8"), parser=parser)

    def elements_equal(e1, e2):
        if e1.tag != e2.tag:
            return False
        if (e1.text or '').strip() != (e2.text or '').strip():
            return False
        if (e1.tail or '').strip() != (e2.tail or '').strip():
            return False
        if sorted(e1.attrib.items()) != sorted(e2.attrib.items()):
            return False
        if len(e1) != len(e2):
            return False
        return all(elements_equal(c1, c2) for c1, c2 in zip(e1, e2))

    root1 = parse(xml1)
    root2 = parse(xml2)

    return elements_equal(root1, root2)

