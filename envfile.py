"""Read and write a subset of dotenv files."""
from __future__ import annotations


def parse_env(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        if "=" not in line:
            raise ValueError(f"missing '=': {line}")
        key, value = line.split("=", 1)
        key = key.strip()
        if not key or any(ch.isspace() for ch in key):
            raise ValueError(f"invalid key: {key}")
        out[key] = _unquote(value.strip())
    return out


def overlay_env(base: dict[str, str], extra: dict[str, str]) -> dict[str, str]:
    merged = dict(base)
    merged.update(extra)
    for key in merged:
        if not key or any(ch.isspace() for ch in key):
            raise ValueError(f"invalid key: {key}")
    return merged


def changed_keys(before: dict[str, str], after: dict[str, str]) -> list[str]:
    seen: list[str] = []
    for key in list(before) + [key for key in after if key not in before]:
        if key in seen:
            continue
        if before.get(key) != after.get(key):
            seen.append(key)
    return seen


def without_keys(data: dict[str, str], keys: list[str]) -> dict[str, str]:
    skip = set(keys)
    return {key: value for key, value in data.items() if key not in skip}


def shared_keys(left: dict[str, str], right: dict[str, str]) -> list[str]:
    return [key for key in left if key in right]


def only_left(left: dict[str, str], right: dict[str, str]) -> list[str]:
    return [key for key in left if key not in right]


def only_right(left: dict[str, str], right: dict[str, str]) -> list[str]:
    return [key for key in right if key not in left]


def blank_keys(data: dict[str, str]) -> list[str]:
    return [key for key, value in data.items() if value == ""]


def filled_keys(data: dict[str, str]) -> list[str]:
    return [key for key, value in data.items() if value != ""]


def key_count(data: dict[str, str]) -> int:
    return len(data)


def blank_count(data: dict[str, str]) -> int:
    return len(blank_keys(data))


def filled_count(data: dict[str, str]) -> int:
    return len(filled_keys(data))


def emit_env(data: dict[str, str]) -> str:
    lines = []
    for key, value in data.items():
        if not key or any(ch.isspace() for ch in key):
            raise ValueError(f"invalid key: {key}")
        lines.append(f"{key}={_quote(value)}")
    return "\n".join(lines) + ("\n" if lines else "")


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _quote(value: str) -> str:
    if value == "" or any(ch in value for ch in " #\""):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return value

def shared_count(left: dict[str, str], right: dict[str, str]) -> int:
    return len(shared_keys(left, right))

def only_left_count(left: dict[str, str], right: dict[str, str]) -> int:
    return len(only_left(left, right))

def only_right_count(left: dict[str, str], right: dict[str, str]) -> int:
    return len(only_right(left, right))

def all_filled(data: dict[str, str]) -> bool:
    return bool(data) and blank_count(data) == 0

def all_blank(data: dict[str, str]) -> bool:
    return bool(data) and filled_count(data) == 0

def has_changes(before: dict[str, str], after: dict[str, str]) -> bool:
    return len(changed_keys(before, after)) > 0
