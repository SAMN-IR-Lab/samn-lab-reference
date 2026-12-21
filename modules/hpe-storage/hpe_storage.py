"""Synthetic storage-path screening; not a vendor compatibility database."""
from dataclasses import dataclass

FORMS = frozenset({"SFF", "LFF", "E3.S", "M.2"})
PROTOCOLS = frozenset({"SAS", "SATA", "NVME"})
ROUTE_KINDS = frozenset({"hardware_raid", "hba", "direct", "software", "unknown"})


@dataclass(frozen=True)
class Result:
    install: str
    hardware_raid: str
    reason: str


def assess(*, drive_form: str, bay_form: str, protocol: str,
           path_protocols: frozenset[str], route_kind: str,
           route_documented: bool | None,
           part_documented: bool | None,
           conditions_pending: bool = False) -> Result:
    """Screen a single synthetic drive path, not an array or equipment SKU.

    Documentation flags are user-supplied evidence. False/None means that
    support has not been established, not proof of incompatibility.
    A positive screen is conditional for RAID: mode, levels and the other
    drives must still be checked.
    """
    if drive_form not in FORMS or bay_form not in FORMS:
        raise ValueError("unsupported physical form factor")
    if protocol not in PROTOCOLS:
        raise ValueError("unsupported drive protocol")
    if not isinstance(path_protocols, frozenset) or not path_protocols or not path_protocols <= PROTOCOLS:
        raise ValueError("path_protocols must be a nonempty frozenset of known protocols")
    if route_kind not in ROUTE_KINDS:
        raise ValueError("invalid connection type")
    for flag in (route_documented, part_documented):
        if flag is not None and type(flag) is not bool:
            raise ValueError("documentation flags must be bool or None")
    if type(conditions_pending) is not bool:
        raise ValueError("conditions_pending must be bool")

    if drive_form != bay_form:
        install, reason = "incompatible", "physical form differs"
    elif protocol not in path_protocols:
        install, reason = "incompatible", "protocol absent on specified path"
    elif route_kind == "unknown" or route_documented is not True:
        install, reason = "unknown", "connection not documented"
    elif part_documented is not True:
        install, reason = "unknown", "part support not documented"
    elif conditions_pending:
        install, reason = "conditional", "additional installation checks remain"
    else:
        install, reason = "screen_pass", "provided form, protocol and evidence match"

    if route_kind in {"direct", "hba", "software"}:
        raid = "not_hardware_raid"
    elif install in {"incompatible", "unknown"}:
        raid = install
    else:
        raid = "conditional"
    return Result(install, raid, reason)


if __name__ == "__main__":
    print(assess(drive_form="SFF", bay_form="SFF", protocol="SAS",
                 path_protocols=frozenset({"SAS", "SATA"}),
                 route_kind="hardware_raid", route_documented=True,
                 part_documented=True))
