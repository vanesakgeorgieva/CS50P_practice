def main():
    sample = ["20", "ERR", "40", "170", ""]
    print(clean_readings(sample))


def clean_readings(raw: list[str]) -> dict:
    valid = 0
    skipped = 0
    total = 0.0
    for item in raw:
        try:
            value = float(item)
        except ValueError:
            skipped += 1
            continue
        if 0 <= value <= 120:
            total += value
            valid += 1
        else:
            skipped += 1
    if valid == 0:
        raise ValueError("No valid readings")
        
    return {
        "valid": valid,
        "skipped": skipped,
        "average": round(total / valid, 2),
    }


if __name__ == "__main__":
    main()

'''
IoT sensors occasionally emit corrupted strings ("ERR", "N/A", "") or impossible spikes outside valid physical limits.
Filter out bad readings with try/except and summarize the clean data.

SPECIFICATION
Implement clean_readings(raw: list[str]) -> dict.
Attempt to parse each item in raw as a float using try/except ValueError.
Keep only valid floats within [0, 120] inclusive; count everything else (unparseable or out-of-range) as skipped.
If zero valid readings remain, raise ValueError("No valid readings").
Return {"valid": int, "skipped": int, "average": float} with average rounded to 2 decimals.
'''