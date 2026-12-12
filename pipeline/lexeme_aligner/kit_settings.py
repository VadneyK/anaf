"""Per-language repair settings from a lashon kit, with config/language_switches.json as the fallback (2026-12-12, on the owner's word
via the lashon session: the builder reads a language's settings from its kit where lashon has one; the config entry stays until a build
from the kit has been shown equal to a build from the config and the owner says to remove it).

    setting("verb_complex", "hin") -> {"value", "measured_on", "list", "from"} or None (off)

`from` = "lashon kit <iso>" or "config"; the builder names it in the manifest note. ALIGNER_KITS=0 reads the config only (the check
build); ALIGNER_<SWITCH>=0 turns the switch off as before. Only switches lashon's kits.switches() knows are read from a kit."""
from lexeme_aligner import language_switches as lsw

KIT_SWITCHES = ("verb_complex", "kind_mismatch")      # the switches lashon's kits.switches() can hold (the test walks these)
_TABLE = {"verb_complex": lambda path: __import__("lexeme_aligner.verb_complex", fromlist=["table"]).table(path)}


def setting(name: str, iso: str) -> dict | None:
    """Kit first, config as fallback: the value and measured_on through lashon's language_switches (which reads the kit since
    2026-12-12), the list from the kit or from the config's table, and where it was read."""
    v = lsw.setting(name, iso)
    if v is None:
        return None
    k = lsw.from_kit(name, iso)
    if k is not None:
        lst = k.get("list")
    else:
        e = lsw._config()[name][iso]; lst = _TABLE[name](e["table"]) if name in _TABLE and "table" in e else None
    return {"value": v, "measured_on": lsw.measured_on(name, iso), "list": lst, "from": lsw.source(name, iso)}
