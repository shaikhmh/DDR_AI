def merge_reports(inspection_data, thermal_data):
    merged = []

    max_len = max(len(inspection_data), len(thermal_data))

    for i in range(max_len):
        inspection = inspection_data[i] if i < len(inspection_data) else None
        thermal = thermal_data[i] if i < len(thermal_data) else None

        inspection_text = inspection["text"] if inspection else "Not Available"
        thermal_text = thermal["text"] if thermal else "Not Available"

        # Detect conflict
        conflict = None
        if "no" in inspection_text.lower() and ("hot" in thermal_text.lower() or "moisture" in thermal_text.lower()):
            conflict = "Conflict: Inspection shows no issue, but thermal indicates anomaly."

        merged.append({
            "area": f"Area {i+1}",
            "inspection": inspection_text,
            "thermal": thermal_text,
            "images": (inspection["images"] if inspection else []) + (thermal["images"] if thermal else []),
            "conflict": conflict
        })

    return merged