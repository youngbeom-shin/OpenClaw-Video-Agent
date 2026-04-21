from config import MAX_GAP, MIN_DURATION

def build_segments(timestamps):
    segments = []
    start = None
    last = None

    for t in timestamps:
        if start is None:
            start = t
            last = t
        elif t - last <= MAX_GAP:
            last = t
        else:
            if last - start >= MIN_DURATION:
                segments.append((start, last))
            start = t
            last = t

    if start and (last - start >= MIN_DURATION):
        segments.append((start, last))

    return segments
