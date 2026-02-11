"""Helper functions for scripts"""

import xml.etree.ElementTree as ET
from pathlib import Path

def get_label_colors(xml_path, default_palette="magma"):
    """
    Parses Label Studio XML for colors.
    Returns a dictionary of {label: color} or the name of a default palette.
    """
    path = Path(xml_path)

    if not path.exists():
        print(f"Warning: {xml_path} not found. Using {default_palette} palette.")
        return default_palette

    try:
        tree = ET.parse(path)
        root = tree.getroot()

        color_map = {}
        for label in root.findall(".//Label"):
            name = label.get("value")
            color = label.get("background")
            if name and color:
                color_map[name] = color

        # If the XML exists but has no labels, return the default
        return color_map if color_map else default_palette

    except Exception as e:
        print(f"Error parsing XML: {e}. Falling back to {default_palette}.")
        return default_palette