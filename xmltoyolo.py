import os
import xml.etree.ElementTree as ET

def convert_bbox(size, box):
    """
    Convert PASCAL VOC bounding box format to YOLO format.
    """
    dw = 1.0 / size[0]
    dh = 1.0 / size[1]
    x = (box[0] + box[1]) / 2.0 - 1
    y = (box[2] + box[3]) / 2.0 - 1
    w = box[1] - box[0]
    h = box[3] - box[2]
    x = x * dw
    w = w * dw
    y = y * dh
    h = h * dh
    return (x, y, w, h)

def parse_xml_to_yolo(xml_folder, yolo_folder, class_mapping):
    """
    Convert XML files in a folder to YOLO format.
    
    :param xml_folder: Path to folder containing XML files.
    :param yolo_folder: Path to save YOLO format files.
    :param class_mapping: Dictionary mapping class names to class indices.
    """
    if not os.path.exists(yolo_folder):
        os.makedirs(yolo_folder)
    
    for xml_file in os.listdir(xml_folder):
        if not xml_file.endswith(".xml"):
            continue
        
        xml_path = os.path.join(xml_folder, xml_file)
        tree = ET.parse(xml_path)
        root = tree.getroot()
        
        size = root.find("size")
        width = int(size.find("width").text)
        height = int(size.find("height").text)
        
        yolo_lines = []
        for obj in root.findall("object"):
            class_name = obj.find("name").text
            if class_name not in class_mapping:
                print(f"Warning: Class {class_name} not in class mapping. Skipping.")
                continue
            
            class_id = class_mapping[class_name]
            bndbox = obj.find("bndbox")
            xmin = float(bndbox.find("xmin").text)
            ymin = float(bndbox.find("ymin").text)
            xmax = float(bndbox.find("xmax").text)
            ymax = float(bndbox.find("ymax").text)
            
            bbox_yolo = convert_bbox((width, height), (xmin, xmax, ymin, ymax))
            yolo_lines.append(f"{class_id} {' '.join(map(str, bbox_yolo))}")
        
        # Save YOLO annotations to .txt file
        yolo_file = os.path.join(yolo_folder, os.path.splitext(xml_file)[0] + ".txt")
        with open(yolo_file, "w") as f:
            f.write("\n".join(yolo_lines))

        print(f"Converted {xml_file} to {yolo_file}")

# Example usage
if __name__ == "__main__":
    # Define paths and class mapping
    xml_folder = "/home/whif/Data/BloodCount/labels/val"
    yolo_folder = "/home/whif/Data/BloodCount/labels/val_yolo"
    class_mapping = {"WBC": 0, "RBC": 1, "Platelets": 2}
    
    parse_xml_to_yolo(xml_folder, yolo_folder, class_mapping)
