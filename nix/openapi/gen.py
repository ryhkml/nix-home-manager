import json
import sys

PREFIX = "#/$defs/oas31"
EXTENSION_REF = "#/$defs/specification-extensions"
ROOT = None


def pointer(root, ref):
    if not isinstance(ref, str) or not ref.startswith("#/"):
        return None
    node = root
    for part in ref[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        if isinstance(node, dict):
            if part not in node:
                return None
            node = node[part]
        elif isinstance(node, list):
            try:
                node = node[int(part)]
            except (ValueError, IndexError):
                return None
        else:
            return None
    return node


def collect(node, props, pats, seen):
    if not isinstance(node, dict) or id(node) in seen:
        return
    seen.add(id(node))
    props.update(node.get("properties", {}))
    pats.update(node.get("patternProperties", {}))
    target = pointer(ROOT, node.get("$ref"))
    if target is not None:
        collect(target, props, pats, seen)
    for key in ("allOf", "anyOf", "oneOf"):
        for sub in node.get(key) or []:
            collect(sub, props, pats, seen)
    for key in ("if", "then", "else"):
        if key in node:
            collect(node[key], props, pats, seen)
    for sub in (node.get("dependentSchemas") or {}).values():
        collect(sub, props, pats, seen)


def hoist(node):
    if isinstance(node, dict):
        if node.get("unevaluatedProperties") is False:
            props, pats = {}, {}
            collect(node, props, pats, set())
            properties = node.setdefault("properties", {})
            for name in props:
                properties.setdefault(name, True)
            if pats:
                patterns = node.setdefault("patternProperties", {})
                for pat in pats:
                    patterns.setdefault(pat, True)
        for value in node.values():
            hoist(value)
    elif isinstance(node, list):
        for item in node:
            hoist(item)


def convert(node):
    if isinstance(node, dict):
        if node.get("$ref") == EXTENSION_REF and "unevaluatedProperties" in node:
            merged = dict(node)
            merged.pop("$ref")
            patterns = dict(merged.get("patternProperties", {}))
            patterns.setdefault("^x-", True)
            merged["patternProperties"] = patterns
            return convert(merged)
        out = {}
        for key, value in node.items():
            if key == "$dynamicAnchor":
                continue
            if key == "$dynamicRef":
                out["$ref"] = PREFIX + "/$defs/schema"
                continue
            if key == "$ref" and isinstance(value, str) and value.startswith("#/"):
                out["$ref"] = PREFIX + value[1:]
                continue
            out[key] = convert(value)
        return out
    if isinstance(node, list):
        return [convert(item) for item in node]
    return node


def main(source, target):
    global ROOT
    ROOT = json.load(open(source))
    ROOT.pop("$id", None)
    hoist(ROOT)
    result = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "OpenAPI Document 3.0/3.1",
        "if": {
            "properties": {"openapi": {"pattern": r"^3\.0\."}},
            "required": ["openapi"],
        },
        "then": {"$ref": "https://spec.openapis.org/oas/3.0/schema/2021-09-28"},
        "else": {
            "if": {
                "properties": {"openapi": {"pattern": r"^3\.1\."}},
                "required": ["openapi"],
            },
            "then": {"$ref": PREFIX},
        },
        "$defs": {"oas31": convert(ROOT)},
    }
    with open(target, "w") as handle:
        json.dump(result, handle, indent=1)
        handle.write("\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
