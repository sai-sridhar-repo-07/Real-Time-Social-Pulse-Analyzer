def check_aspect_alert(aspect, stats, threshold=0.4):
    if not stats:
        return None

    if stats.get("negative", 0) >= threshold:
        return f"{aspect.upper()}_NEGATIVE_TREND"

    return None
