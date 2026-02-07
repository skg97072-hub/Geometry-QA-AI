from shapely import wkt

def load_wkt(filepath):
    with open(filepath, "r") as f:
        content = f.read()
    # Replace newlines with spaces to handle multi-line WKT
    content = content.replace('\n', ' ').replace('\r', ' ')
    wkt_strings = content.split("LINESTRING")
    geometries = []
    for s in wkt_strings[1:]:  # Skip the first empty part
        wkt_str = "LINESTRING" + s.strip()
        if wkt_str:
            try:
                geometries.append(wkt.loads(wkt_str))
            except Exception as e:
                print(f"Skipping invalid WKT: {wkt_str[:50]}... - Error: {e}")
    return geometries
