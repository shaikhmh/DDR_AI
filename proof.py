def merge_reports(inspection, thermal):
    final = {}

    for item in inspection:
        final[item["area"]] = item

    for item in thermal:
        area = item["area"]

        if area in final:
            final[area]["thermal"] = item
        else:
            final[area] = item

    return final