"""Load and query the curated TOML package catalog."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import tomllib

from .models import DesktopProfile, PackageGroup, PackageItem


DEFAULT_CATALOG_PATH = Path(__file__).resolve().parents[2] / "config" / "packages.toml"


@dataclass(frozen=True, slots=True)
class PackageCatalog:
    """In-memory view of curated package groups and package entries."""

    groups: dict[str, PackageGroup]
    packages: tuple[PackageItem, ...]

    def is_group_visible(self, group_id: str, profile: DesktopProfile) -> bool:
        group = self.groups.get(group_id)
        if group is None:
            return False
        return not (profile == "minimal" and group.desktop_only)

    def is_package_visible(self, pkg: PackageItem, profile: DesktopProfile) -> bool:
        return self.is_group_visible(pkg.group, profile)

    def required_for(self, profile: DesktopProfile) -> set[str]:
        return {
            pkg.name
            for pkg in self.packages
            if pkg.required and self.is_package_visible(pkg, profile)
        }

    def default_selected_for(self, profile: DesktopProfile) -> set[str]:
        selected: set[str] = set()
        for pkg in self.packages:
            if not self.is_package_visible(pkg, profile):
                continue
            if pkg.required:
                selected.add(pkg.name)
            elif profile == "minimal" and pkg.minimal_default:
                selected.add(pkg.name)
            elif profile == "kde" and pkg.default:
                selected.add(pkg.name)
        return selected

    @property
    def required_names(self) -> set[str]:
        return self.required_for("kde")

    @property
    def default_selected_names(self) -> set[str]:
        return self.default_selected_for("kde")

    def by_name(self, name: str) -> PackageItem | None:
        for pkg in self.packages:
            if pkg.name == name:
                return pkg
        return None

    def by_group(self, group_id: str) -> list[PackageItem]:
        return [pkg for pkg in self.packages if pkg.group == group_id]


def load_catalog(path: Path | None = None) -> PackageCatalog:
    """Load curated groups and packages from a TOML file."""
    catalog_path = path or DEFAULT_CATALOG_PATH
    with catalog_path.open("rb") as f:
        raw = tomllib.load(f)

    groups: dict[str, PackageGroup] = {}
    for group_id, group_data in raw.get("groups", {}).items():
        groups[group_id] = PackageGroup(
            id=group_id,
            title=str(group_data["title"]),
            description=str(group_data["description"]),
            locked=bool(group_data.get("locked", False)),
            desktop_only=bool(group_data.get("desktop_only", False)),
        )

    packages: list[PackageItem] = []
    seen_names: set[str] = set()
    for entry in raw.get("packages", []):
        name = str(entry["name"]).strip()
        if not name or name in seen_names:
            raise ValueError(f"Duplicate or empty package name in catalog: {name!r}")
        group_id = str(entry["group"])
        if group_id not in groups:
            raise ValueError(f"Package {name!r} references unknown group {group_id!r}")
        seen_names.add(name)
        default_val = bool(entry.get("default", False))
        min_default = bool(
            entry.get(
                "minimal_default",
                default_val if not groups[group_id].desktop_only else False,
            )
        )
        packages.append(
            PackageItem(
                name=name,
                repo=str(entry.get("repo", "extra")),
                group=group_id,
                required=bool(entry.get("required", False)),
                default=default_val,
                summary=str(entry["summary"]),
                reason=str(entry["reason"]),
                minimal_default=min_default,
            )
        )

    return PackageCatalog(groups=groups, packages=tuple(packages))
