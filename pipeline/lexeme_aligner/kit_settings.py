"""Per-language repair settings from a lashon kit, with config/language_switches.json as the fallback (2026-12-12, on the owner's word
via the lashon session: the builder reads a language's settings from its kit where lashon has one; the config entry stays until a build
from the kit has been shown equal to a build from the config and the owner says to remove it).

    setting("verb_complex", "hin") -> {"value", "measured_on", "list", "from"} or None (off)

`from` = "lashon kit <iso>" or "config"; the builder names it in the manifest note. ALIGNER_KITS=0 reads the config only (the check
build); ALIGNER_<SWITCH>=0 turns the switch off as before. Only switches lashon's kits.switches() knows are read from a kit."""
import os

from lexeme_aligner import language_switches as lsw

KIT_SWITCHES = ("verb_complex",)
_TABLE = {"verb_complex": lambda path: __import__("lexeme_aligner.verb_complex", fromlist=["table"]).table(path)}


def _kit(name: str, iso: str):
    if os.environ.get("ALIGNER_KITS", "") == "0" or name not in KIT_SWITCHES:
        return None
    from lashon import kits
    if iso not in kits.available():
        return None
    return kits.switches(iso).get(name)


def setting(name: str, iso: str) -> dict | None:
    if os.environ.get(f"ALIGNER_{name.upper()}", "") == "0":
        return None
    k = _kit(name, iso)
    if k is not None:
        return {"value": k["value"], "measured_on": list(k["measured_on"]), "list": k.get("list"), "from": f"lashon kit {iso}"}
    v = lsw.setting(name, iso)
    if v is None:
        return None
    e = lsw._config()[name][iso]
    return {"value": v, "measured_on": lsw.measured_on(name, iso), "list": _TABLE[name](e["table"]) if "table" in e else None,
            "from": "config"}
