from pathlib import Path
import xml.sax


class StudentHandler(xml.sax.ContentHandler):
    def __init__(self):
        super().__init__()
        self.current_tag = ""
        self.buffer = []
        self.student_data = {}
        self.count = 0

    def startElement(self, name, attrs):
        self.current_tag = name
        self.buffer = []

        if name == "student":
            self.student_data = {
                "id": attrs.get("id", "N/A"),
                "program": attrs.get("program", "N/A"),
                "name": "",
                "grade": "",
            }

    def characters(self, content):
        if self.current_tag in ("name", "grade"):
            self.buffer.append(content)

    def endElement(self, name):
        text = "".join(self.buffer).strip()

        if name == "name":
            self.student_data["name"] = text
        elif name == "grade":
            self.student_data["grade"] = text
        elif name == "student":
            self.count += 1
            print(f"Student ID   : {self.student_data['id']}")
            print(f"Student Name : {self.student_data['name']}")
            print(f"Program      : {self.student_data['program']}")
            print(f"Grade        : {self.student_data['grade']}")
            print("-" * 35)
            self.student_data = {}

        self.current_tag = ""
        self.buffer = []


def main():
    xml_path = Path(__file__).resolve().parent / "Data" / "students.xml"
    parser = xml.sax.make_parser()
    parser.setFeature(xml.sax.handler.feature_namespaces, False)

    handler = StudentHandler()
    parser.setContentHandler(handler)
    parser.parse(str(xml_path))

    print(f"Total student records processed: {handler.count}")


if __name__ == "__main__":
    main()