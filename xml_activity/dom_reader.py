from pathlib import Path
from xml.dom import minidom

NAMESPACE_URI = "http://example.edu/ipt1"


def get_child_text(parent_node, tag_name):
    elements = parent_node.getElementsByTagNameNS(NAMESPACE_URI, tag_name)
    if not elements:
        return ""
    return "".join(
        child.nodeValue for child in elements[0].childNodes if child.nodeValue
    ).strip()


def main():
    xml_path = Path(__file__).resolve().parent / "Data" / "students.xml"
    doc = minidom.parse(str(xml_path))

    students = doc.getElementsByTagNameNS(NAMESPACE_URI, "student")

    for student in students:
        student_id = student.getAttribute("id")
        program = student.getAttribute("program")
        name = get_child_text(student, "name")
        grade = get_child_text(student, "grade")

        print(f"Student ID   : {student_id}")
        print(f"Student Name : {name}")
        print(f"Program      : {program}")
        print(f"Grade        : {grade}")
        print("-" * 35)

    print(f"Total student records processed: {len(students)}")


if __name__ == "__main__":
    main()