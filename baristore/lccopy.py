"""Canonical names and icon mappings for secondary LiveContainer copies (LiveContainer2..N).
Must stay identical to LCUtils.m in MyLullaby/LiveContainer."""

import re

_COPY_RE = re.compile(r"^LiveContainer([2-9]|[1-9]\d+)$")

_DISPLAY_NAMES = (
    "LCalendar", "LStar", "LCompass", "LMoon", "LCloud",
    "LWave", "LPrism", "LLeaf", "LOrbit",
    "LNote", "LMist", "LWind", "LSpark", "LDrop",
    "LBloom", "LPeak", "LPath", "LStream", "LGlow",
    "LDawn", "LDusk", "LDrift", "LFrost", "LEcho",
    "LHorizon", "LBreeze", "LTide", "LAmber", "LVelvet",
)

_ICON_CYCLE = (
    "AppIconCompass", "AppIconMoon", "AppIconCloud",
    "AppIconWave", "AppIconPrism", "AppIconLeaf", "AppIconOrbit",
)

_ICON_BASE = (
    "https://raw.githubusercontent.com/MyLullaby/LiveContainer/main/"
    "Resources/Assets.xcassets"
)


def parse_copy(name):
    """Return integer slot >= 2 for 'LiveContainer<N>', else None."""
    if not isinstance(name, str):
        return None
    m = _COPY_RE.match(name)
    return int(m.group(1)) if m else None


def is_copy(name):
    return parse_copy(name) is not None


def display_name(name):
    idx = parse_copy(name)
    if idx is None:
        return name
    offset = idx - 2
    if offset < len(_DISPLAY_NAMES):
        return _DISPLAY_NAMES[offset]
    return "LStudio%d" % idx


def icon_name(name):
    idx = parse_copy(name)
    if idx == 2:
        return "AppIconCalendar"
    if idx == 3:
        return "AppIconSparkles"
    if idx is not None and idx >= 4:
        return _ICON_CYCLE[(idx - 4) % len(_ICON_CYCLE)]
    return "AppIconGrey"


def icon_url(name):
    icon = icon_name(name)
    if not icon.startswith("AppIcon") or icon == "AppIconGrey":
        return ""
    tag = icon[len("AppIcon"):]
    return "%s/%s.appiconset/%s-Light.png" % (_ICON_BASE, icon, tag)
