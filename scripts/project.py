from fractions import Fraction


def rate(value):
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError("expected finite numeric values or rational strings") from error


def run(job, base):
    """Compare frame presentation intervals against a target cadence."""
    fps = rate(job["fps"])
    tolerance = rate(job["tolerance_ms"])
    values = job["timestamps_seconds"]
    if fps <= 0 or tolerance < 0 or not isinstance(values, list) or len(values) < 2:
        raise ValueError("expected positive fps, nonnegative tolerance and at least two timestamps")
    timestamps = [rate(value) for value in values]
    expected = 1000 / fps
    flags = []
    for index, (start, end) in enumerate(zip(timestamps, timestamps[1:]), 1):
        interval = (end - start) * 1000
        if interval <= 0:
            kind = "non-increasing"
        elif interval > expected + tolerance:
            kind = "long"
        elif interval < expected - tolerance:
            kind = "short"
        else:
            continue
        flags.append({"frame": index, "interval_ms": round(float(interval), 6), "kind": kind})
    return {"expected_interval_ms": round(float(expected), 6), "frames": len(timestamps), "flags": flags}
