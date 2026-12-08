def parse_items(raw: str) -> list[int]:
    return [int(x) for x in raw.split(",")]
