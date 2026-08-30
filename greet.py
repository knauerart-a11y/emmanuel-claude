"""A tiny greeting utility."""


def greeting(name: str, hour: int) -> str:
    """Return a time-appropriate greeting for `name` at the given `hour` (0-23)."""
    if hour < 12:
        period = "morning"
    elif hour < 18:
        period = "afternoon"
    else:
        period = "evening"
    return f"Good {period}, {name}!"


if __name__ == "__main__":
    import sys
    from datetime import datetime

    name = sys.argv[1] if len(sys.argv) > 1 else "there"
    print(greeting(name, datetime.now().hour))
