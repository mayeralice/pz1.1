from contextlib import contextmanager


@contextmanager
def temporary_settings(settings, **changes):
    old = {}
    missing = set()

    for key in changes:
        if key in settings:
            old[key] = settings[key]
        else:
            missing.add(key)

    settings.update(changes)

    try:
        yield settings
    finally:
        for key in changes:
            if key in missing:
                settings.pop(key, None)
            else:
                settings[key] = old[key]