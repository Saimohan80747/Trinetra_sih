def is_inside_polygon(polygon, lat, lon):
    """
    Ray Casting Algorithm - Point in Polygon
    polygon: list of [longitude, latitude] pairs
    lat, lon: query point coordinates
    """
    n = len(polygon)
    inside = False
    j = n - 1  # previous vertex

    for i in range(n):
        xi, yi = polygon[i][0], polygon[i][1]  # [lon, lat]
        xj, yj = polygon[j][0], polygon[j][1]

        # Ray crossing condition
        intersects = ((yi > lon) != (yj > lon)) and \
                     (lat < (xj - xi) * (lon - yi) / (yj - yi) + xi)

        if intersects:
            inside = not inside
        j = i

    return inside


# Your polygon
polygon = [
    [79.75968064178355, 14.153085135850077],
    [79.75934054263963, 14.151414195564913],
    [79.75751980546968, 14.151855714894326],
    [79.75830024063303, 14.153529929995857],
    [79.75968064178355, 14.153085135850077]
]

# Test points
test_points = [
    (79.75870, 14.15260),   # likely INSIDE
    (79.76000, 14.15000),   # likely OUTSIDE
    (79.75800, 14.15200),   # likely INSIDE
]

for lat, lon in test_points:
    result = is_inside_polygon(polygon, lat, lon)
    print(f"Point ({lat}, {lon}) → Inside: {result}")