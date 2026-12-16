def main():
    duration = input("Duration (HH:MM:SS): ")
    speed = float(input("Speed: "))
    print(f"{adjusted_minutes(duration, speed)} min")


def adjusted_minutes(duration: str, speed: float) -> float:
    hours, minutes, seconds = map(int, duration.split(":"))
    total_minutes = (hours * 60) + minutes + (seconds / 60)
    time = total_minutes / speed
    return round(time, 1)


if __name__ == "__main__":
    main()


'''
Watching a 2-hour CS50P lecture at 1.5x or 2.0x speed saves time.
Build a helper that calculates how many minutes a video will actually take at a chosen playback speed.

SPECIFICATION
• Implement adjusted_minutes (duration: str, speed: float) → float.
• duration is formatted as "HH:MM:SS" (e.g., "01:30:00").
• Compute total minutes = hours * 60 + minutes + seconds / 60, divide by speed, and return the result rounded to 1 decimal place using round (..., 1).
• In main(), read duration and speed via input(), call adjusted_minutes(), and print f"{mins} min".
'''