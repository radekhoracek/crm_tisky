#!/usr/bin/env python3
"""Lightweight checks for Serie M M/OMS configuration workspaces."""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Iterable


MOMS_NS = "http://www.kwsoft.de/moms/conf"
MTEXT_DOM_NS = "urn:kwsoft:mtext:tonic:dom"
CONFIG_PARAM_RE = re.compile(r"config-param:([A-Za-z0-9_.-]+)")
MTX_CONFIGURATION_RE = re.compile(r"mtx://Configuration/([^\"'\s<>)]+)")
CREATE_FORM_RE = re.compile(r"createForm\(\s*[\"']([^\"']+\.formio)[\"']\s*\)")
DIALOG_ROOT_RE = re.compile(r"dialogData\.add\(\s*\$([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)")
OUTPUT_SETTINGS_REF_RE = re.compile(r"<OutputSettingsRef\b[^>]*\buri\s*=\s*[\"']([^\"']+)[\"']", re.I)
SECRET_HINT_RE = re.compile(r"(password|passwort|secret|token|pwd|client_secret)", re.I)
VARIABLE_RE = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")

SYSTEM_PARAMETER_PREFIXES = ("KW_",)
SYSTEM_PARAMETERS = {
    "STACK_NAME",
    "STACK_RUN_ID",
    "START_TIME",
    "START_TIME_DATE",
    "COLLECT_FOLDER_NAME",
    "TEMP_COLLECT_FOLDER_NAME",
    "DOCUMENT_COLLECTION_NO",
    "DOCUMENT_STACK_POSITION",
    "DOCUMENT_TOTAL_SHEETCOUNT_2",
}


class Reporter:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.info: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def note(self, message: str) -> None:
        self.info.append(message)

    def print(self) -> int:
        for message in self.info:
            print(f"INFO: {message}")
        for message in self.warnings:
            print(f"WARNING: {message}")
        for message in self.errors:
            print(f"ERROR: {message}")
        print(
            f"SUMMARY: {len(self.errors)} error(s), "
            f"{len(self.warnings)} warning(s), {len(self.info)} info message(s)"
        )
        return 1 if self.errors else 0


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def attr(element: ET.Element, name: str) -> str | None:
    for key, value in element.attrib.items():
        if local_name(key) == name:
            return value
    return None


def iter_elements(root: ET.Element, local: str | None = None) -> Iterable[ET.Element]:
    for element in root.iter():
        if local is None or local_name(element.tag) == local:
            yield element


def parse_xml(path: Path, reporter: Reporter) -> ET.Element | None:
    try:
        return ET.parse(path).getroot()
    except ET.ParseError as exc:
        reporter.error(f"{path}: XML parse failed: {exc}")
    except OSError as exc:
        reporter.error(f"{path}: cannot read XML: {exc}")
    return None


def resolve_input(path: Path) -> tuple[Path | None, Path | None]:
    if path.is_file():
        return path, find_workspace_root(path.parent)
    config_file = path / "Configuration" / "moms.conf.xml"
    if config_file.exists():
        return config_file, path
    if path.name == "Configuration" and (path / "moms.conf.xml").exists():
        return path / "moms.conf.xml", find_workspace_root(path)
    return None, None


def find_workspace_root(path: Path) -> Path | None:
    for candidate in [path, *path.parents]:
        if (candidate / "Configuration" / "moms.conf.xml").exists():
            return candidate
        if candidate.name == "Configuration" and (candidate / "moms.conf.xml").exists():
            return candidate.parent
    return None


def duplicate_names(items: Iterable[str]) -> list[str]:
    counts = Counter(item for item in items if item)
    return sorted(name for name, count in counts.items() if count > 1)


def check_unique(root: ET.Element, element_name: str, attr_name: str, reporter: Reporter) -> set[str]:
    values = [attr(element, attr_name) or "" for element in iter_elements(root, element_name)]
    for name in duplicate_names(values):
        reporter.error(f"Duplicate {element_name} {attr_name}: {name}")
    return {value for value in values if value}


def parents(root: ET.Element, needle: ET.Element) -> list[ET.Element]:
    result: list[ET.Element] = []
    found = False

    def walk(element: ET.Element, stack: list[ET.Element]) -> None:
        nonlocal result, found
        if found:
            return
        if element is needle:
            result = stack.copy()
            found = True
            return
        for child in list(element):
            walk(child, [*stack, element])

    walk(root, [])
    return result


def declared_parameters(root: ET.Element, reporter: Reporter) -> tuple[set[str], set[str]]:
    names_seen: list[str] = []
    indexed: set[str] = set()
    for element in iter_elements(root, "Parameter"):
        parent_names = [local_name(parent.tag) for parent in parents(root, element)]
        if "Parameters" not in parent_names:
            continue
        name = attr(element, "name")
        if not name:
            reporter.error("Parameter entry without name attribute")
            continue
        names_seen.append(name)
        if (attr(element, "indexed") or "").lower() == "true":
            indexed.add(name)
    for name in duplicate_names(names_seen):
        reporter.error(f"Duplicate M/OMS parameter name: {name}")
    return set(names_seen), indexed


def is_system_parameter(name: str) -> bool:
    return name in SYSTEM_PARAMETERS or any(name.startswith(prefix) for prefix in SYSTEM_PARAMETER_PREFIXES)


def check_stack_groups(root: ET.Element, reporter: Reporter) -> None:
    groups = {attr(element, "groupId") for element in iter_elements(root, "StackGroupID")}
    groups.discard(None)
    for stack in iter_elements(root, "Stack"):
        stack_name = attr(stack, "name") or "<unnamed>"
        group = attr(stack, "stackGroupID")
        if group and group not in groups:
            reporter.error(f"Stack {stack_name} references undeclared stackGroupID {group}")


def check_printing(root: ET.Element, reporter: Reporter) -> None:
    print_types = {attr(element, "nameId") for element in iter_elements(root, "PrintType")}
    print_types.discard(None)
    queues = {attr(element, "nameId") for element in iter_elements(root, "PrinterQueue")}
    queues.discard(None)
    for queue in iter_elements(root, "PrinterQueue"):
        queue_name = attr(queue, "nameId") or "<unnamed>"
        print_type = attr(queue, "printTypeId")
        if print_type and print_type not in print_types:
            reporter.error(f"PrinterQueue {queue_name} references undeclared PrintType {print_type}")
    for element in iter_elements(root):
        queue_ref = attr(element, "printerQueue")
        if queue_ref and queue_ref not in queues:
            reporter.warn(f"printerQueue reference {queue_ref} is not declared under PrinterQueues")


def check_mail(root: ET.Element, reporter: Reporter) -> None:
    servers = {attr(element, "serverId") for element in iter_elements(root, "MailServer")}
    users = {attr(element, "userId") for element in iter_elements(root, "MailServerUser")}
    servers.discard(None)
    users.discard(None)
    for element in iter_elements(root):
        server_ref = attr(element, "mailServer")
        if server_ref and server_ref not in servers:
            reporter.warn(f"mailServer reference {server_ref} is not declared under MailServers")
        user_ref = attr(element, "mailServerUser") or attr(element, "mailUser")
        if user_ref and user_ref not in users:
            reporter.warn(f"mail user reference {user_ref} is not declared under MailServerUsers")


def collect_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def parse_properties(path: Path) -> set[str]:
    keys: set[str] = set()
    for raw_line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or line.startswith("!"):
            continue
        if line.endswith("\\"):
            line = line[:-1].rstrip()
        match = re.match(r"([^:=\s]+)\s*[:=]", line)
        if match:
            keys.add(match.group(1).strip())
    return keys


def check_config_params(moms_file: Path, workspace: Path | None, reporter: Reporter) -> None:
    text = collect_text(moms_file)
    config_keys = sorted(set(CONFIG_PARAM_RE.findall(text)))
    if not config_keys:
        return
    reporter.note(f"Found {len(config_keys)} config-param key(s): {', '.join(config_keys)}")
    if not workspace:
        reporter.warn("Cannot locate workspace root; skipping environment property coverage checks")
        return
    property_files = sorted(workspace.rglob("*-moms.conf.properties"))
    if not property_files:
        reporter.warn("No *-moms.conf.properties files found for config-param coverage checks")
        return
    property_keys = {path: parse_properties(path) for path in property_files}
    for key in config_keys:
        present = [path for path, keys in property_keys.items() if key in keys]
        if not present:
            reporter.error(f"config-param:{key} is not present in any *-moms.conf.properties file")
            continue
        missing = [path for path, keys in property_keys.items() if key not in keys]
        if missing:
            names = ", ".join(str(path.relative_to(workspace)) for path in missing)
            reporter.warn(f"config-param:{key} is missing in: {names}")
        if SECRET_HINT_RE.search(key):
            reporter.note(f"Secret-like property key checked without printing its value: {key}")


def mtext_destinations(workspace: Path | None, reporter: Reporter) -> set[str]:
    if not workspace:
        return set()
    mtext_file = workspace / "Configuration" / "mtext.conf.xml"
    if not mtext_file.exists():
        return set()
    root = parse_xml(mtext_file, reporter)
    if root is None:
        return set()
    return {attr(element, "name") for element in iter_elements(root, "destination") if attr(element, "name")}


def mtext_destination_details(workspace: Path | None, reporter: Reporter) -> dict[str, dict[str, object]]:
    if not workspace:
        return {}
    mtext_file = workspace / "Configuration" / "mtext.conf.xml"
    if not mtext_file.exists():
        return {}
    root = parse_xml(mtext_file, reporter)
    if root is None:
        return {}
    details: dict[str, dict[str, object]] = {}
    for destination in iter_elements(root, "destination"):
        name = attr(destination, "name")
        if not name:
            continue
        xml = ET.tostring(destination, encoding="unicode")
        mime_types = {
            attr(renderer, "mime-type")
            for renderer in iter_elements(destination, "renderer")
            if attr(renderer, "mime-type")
        }
        key_names = {attr(element, "name") for element in iter_elements(destination, "key") if attr(element, "name")}
        key_names.discard(None)
        metadata_types = {
            attr(element, "type")
            for element in iter_elements(destination, "metadata")
            if attr(element, "type")
        }
        metadata_types.discard(None)
        key_handler_names: set[str] = set()
        has_key_handler = False
        for element in iter_elements(destination):
            local = local_name(element.tag)
            if local == "key-handler":
                has_key_handler = True
            elif local == "keynames" and element.text:
                key_handler_names.update(part.strip() for part in element.text.split(",") if part.strip())
        details[name] = {
            "is_afp": any("afp" in str(mime).lower() for mime in mime_types if mime),
            "key_names": key_names,
            "variables": set(VARIABLE_RE.findall(xml)),
            "metadata_types": metadata_types,
            "has_key_handler": has_key_handler,
            "key_handler_names": key_handler_names,
            "mime_types": mime_types,
        }
    return details


def check_mtext_destinations(root: ET.Element, workspace: Path | None, reporter: Reporter) -> None:
    destinations = mtext_destinations(workspace, reporter)
    refs: set[str] = set()
    for element in iter_elements(root):
        for key, value in element.attrib.items():
            name = local_name(key)
            if name in {"destination", "destinationName"} and value:
                refs.add(value)
    if not refs:
        return
    if not destinations:
        reporter.warn("Destination references found, but Configuration/mtext.conf.xml was not available")
        return
    for ref in sorted(refs):
        if ref not in destinations:
            reporter.warn(f"M/TEXT destination reference {ref} is not declared in mtext.conf.xml")


def describe_parent(element: ET.Element, root: ET.Element, local: str, attr_name: str) -> str:
    for parent in reversed(parents(root, element)):
        if local_name(parent.tag) == local:
            return attr(parent, attr_name) or f"<unnamed {local}>"
    return f"<unknown {local}>"


def immediate_parent(root: ET.Element, needle: ET.Element) -> ET.Element | None:
    chain = parents(root, needle)
    return chain[-1] if chain else None


def check_renderer_key_configuration(
    root: ET.Element,
    parameters: set[str],
    workspace: Path | None,
    reporter: Reporter,
) -> None:
    details = mtext_destination_details(workspace, reporter)
    for name, item in sorted(details.items()):
        if not item.get("is_afp"):
            continue
        metadata_types = ", ".join(sorted(item["metadata_types"])) or "none"
        key_count = len(item["key_names"])
        handler = "yes" if item["has_key_handler"] else "no"
        reporter.note(
            f"M/TEXT AFP destination {name}: metadata type(s) {metadata_types}; "
            f"{key_count} <key> declaration(s); key-handler={handler}"
        )

    for key_config in iter_elements(root, "KeyConfiguration"):
        stack_name = describe_parent(key_config, root, "Stack", "name")
        extension_name = describe_parent(key_config, root, "StackExtension", "name")
        extension_config = next(
            (parent for parent in reversed(parents(root, key_config)) if local_name(parent.tag) == "ExtensionConfiguration"),
            None,
        )
        destination = attr(extension_config, "destination") if extension_config is not None else None
        mappings: list[str] = []
        for key_parameter in iter_elements(key_config, "KeyParameter"):
            source = attr(key_parameter, "parameter-name") or attr(key_parameter, "parameterName")
            source_type = attr(key_parameter, "parameter-type") or attr(key_parameter, "parameterType") or "<unknown>"
            key_name = attr(key_parameter, "key-name") or attr(key_parameter, "keyName")
            group_element = immediate_parent(root, key_parameter)
            group = local_name(group_element.tag) if group_element is not None else "<unknown>"
            if not source:
                reporter.warn(f"{stack_name}/{extension_name}: KeyParameter without parameter-name")
            if not key_name:
                reporter.warn(f"{stack_name}/{extension_name}: KeyParameter without key-name")
            if (
                source
                and source_type == "M/OMS-Parameter"
                and source not in parameters
                and not is_system_parameter(source)
            ):
                reporter.warn(f"{stack_name}/{extension_name}: key source M/OMS parameter {source} is not declared")
            if not (source and key_name):
                continue
            mappings.append(f"{group}:{source}->{key_name}")
            destination_details = details.get(destination or "")
            if destination_details and destination_details.get("is_afp"):
                visible_keys = (
                    destination_details["key_names"]
                    | destination_details["variables"]
                    | destination_details["key_handler_names"]
                )
                if key_name not in visible_keys and not destination_details.get("has_key_handler"):
                    reporter.warn(
                        f"{stack_name}/{extension_name}: AFP key {key_name} is not visible in "
                        f"M/TEXT destination {destination}"
                    )
        if mappings:
            target = f" destination {destination}" if destination else ""
            reporter.note(f"Renderer key configuration {stack_name}/{extension_name}{target}: {', '.join(mappings)}")


def check_parameter_references(root: ET.Element, parameters: set[str], indexed: set[str], reporter: Reporter) -> None:
    referenced_select: set[str] = set()
    referenced_sort: set[str] = set()
    referenced_generic: set[str] = set()
    for element in iter_elements(root):
        name = local_name(element.tag)
        for key, value in element.attrib.items():
            local = local_name(key)
            if local in {"parameterName", "parameter-name"} and value:
                if name in {"Equal", "NotEqual", "Like", "Greater", "GreaterOrEqual", "Less", "LessOrEqual"}:
                    referenced_select.add(value)
                elif name == "SortParameter":
                    referenced_sort.add(value)
                else:
                    referenced_generic.add(value)
    for ref in sorted(referenced_select | referenced_sort):
        if ref not in parameters and not is_system_parameter(ref):
            reporter.warn(f"Parameter reference {ref} is not declared under Parameters")
    for ref in sorted(referenced_sort):
        if ref in parameters and ref not in indexed:
            reporter.warn(f"SortParameter {ref} is declared but not indexed=true")
    for ref in sorted(referenced_generic):
        if ref not in parameters and not is_system_parameter(ref):
            reporter.note(f"Generic parameter reference {ref} is not declared; it may be runtime-only")


def path_from_resource(resource: str) -> Path:
    normalized = resource.replace("\\", "/").strip("/")
    return Path(*[part for part in normalized.split("/") if part])


def normalize_token(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", value.lower())


def cdata_value(element: ET.Element | None) -> str:
    if element is None:
        return ""
    text = "".join(element.itertext()).strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in {"'", '"'}:
        return text[1:-1]
    return text


def check_configuration_resources(moms_file: Path, workspace: Path | None, reporter: Reporter) -> None:
    if not workspace:
        return
    configuration_root = workspace / "Configuration"
    text = collect_text(moms_file)
    for resource in sorted(set(MTX_CONFIGURATION_RE.findall(text))):
        candidate = configuration_root / path_from_resource(resource)
        if not candidate.exists():
            reporter.warn(f"mtx://Configuration/{resource} does not exist")


def parse_project_file(path: Path) -> ET.Element | None:
    try:
        return ET.parse(path).getroot()
    except ET.ParseError:
        return None


def read_project_graph(workspace: Path) -> dict[str, set[str]]:
    graph: dict[str, set[str]] = {}
    for project_file in workspace.glob("*/.project"):
        project_dir = project_file.parent
        name = project_dir.name
        refs: set[str] = set()
        root = parse_project_file(project_file)
        if root is not None:
            parsed_name = root.findtext(".//name")
            if parsed_name:
                name = parsed_name.strip()
            for ref in root.findall(".//projects/project"):
                if ref.text and ref.text.strip():
                    refs.add(ref.text.strip())
        graph[name] = refs
    return graph


def project_for_file(workspace: Path, file_path: Path) -> str | None:
    try:
        rel = file_path.relative_to(workspace)
    except ValueError:
        return None
    return rel.parts[0] if rel.parts else None


def inherited_projects(graph: dict[str, set[str]], project: str) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()

    def visit(name: str) -> None:
        for ref in sorted(graph.get(name, set())):
            if ref in seen:
                continue
            seen.add(ref)
            result.append(ref)
            visit(ref)

    visit(project)
    return result


def resolve_project_resource(workspace: Path, graph: dict[str, set[str]], current_project: str, ref: str) -> Path | None:
    normalized = ref.replace("\\", "/").lstrip("/")
    parts = [part for part in normalized.split("/") if part]
    if not parts:
        return None
    if (workspace / parts[0]).exists():
        candidate_projects = [parts[0]]
        relative_parts = parts[1:]
    else:
        candidate_projects = [current_project, *inherited_projects(graph, current_project)]
        relative_parts = parts
    for project in candidate_projects:
        candidate = workspace / project / Path(*relative_parts)
        if candidate.exists():
            return candidate
    suffix = Path(*relative_parts)
    for candidate in workspace.rglob(relative_parts[-1]):
        try:
            candidate.relative_to(workspace)
        except ValueError:
            continue
        if Path(*candidate.parts[-len(suffix.parts):]) == suffix:
            return candidate
    return None


def resolve_formio(workspace: Path, graph: dict[str, set[str]], current_project: str, ref: str) -> Path | None:
    return resolve_project_resource(workspace, graph, current_project, ref)


def outputsettings_files(workspace: Path) -> list[Path]:
    return sorted(path for path in workspace.rglob("*") if path.is_file() and path.suffix.lower() == ".outputsettings")


def mtext_oms_status(workspace: Path | None, reporter: Reporter) -> tuple[bool, bool]:
    if not workspace:
        return False, False
    mtext_file = workspace / "Configuration" / "mtext.conf.xml"
    if not mtext_file.exists():
        return False, False
    root = parse_xml(mtext_file, reporter)
    if root is None:
        return False, False
    for destination in iter_elements(root, "destination"):
        if attr(destination, "name") != "OMS":
            continue
        destination_xml = ET.tostring(destination, encoding="unicode")
        has_postprocessor = "OmsPostProcessor" in destination_xml or "post-processor/oms" in destination_xml
        return True, has_postprocessor
    return False, False


def moms_medium_tokens(root: ET.Element) -> set[str]:
    tokens: set[str] = set()
    for stack in iter_elements(root, "Stack"):
        name = attr(stack, "name")
        if name:
            tokens.add(normalize_token(name))
    selector_names = {"Equal", "NotEqual", "Like", "Greater", "GreaterOrEqual", "Less", "LessOrEqual"}
    for element in iter_elements(root):
        if local_name(element.tag) not in selector_names:
            continue
        if not any(local_name(parent.tag) == "Select" for parent in parents(root, element)):
            continue
        value = attr(element, "value")
        if value:
            tokens.add(normalize_token(value))
    return tokens


def output_parameter_names(root: ET.Element) -> set[str]:
    names: set[str] = set()
    for parameter in iter_elements(root, "Parameter"):
        name_element = next((child for child in list(parameter) if local_name(child.tag) == "Name"), None)
        value = cdata_value(name_element)
        if value:
            names.add(value)
    return names


def check_outputsettings_refs(workspace: Path, reporter: Reporter) -> None:
    graph = read_project_graph(workspace)
    source_files = list(workspace.rglob("*.template")) + list(workspace.rglob("*.model"))
    unresolved: set[str] = set()
    resolved = 0
    for source in source_files:
        refs = OUTPUT_SETTINGS_REF_RE.findall(collect_text(source))
        if not refs:
            continue
        project = project_for_file(workspace, source)
        if not project:
            continue
        for ref in refs:
            target = resolve_project_resource(workspace, graph, project, ref)
            if not target:
                unresolved.add(f"{source.relative_to(workspace)} -> {ref}")
                continue
            resolved += 1
            if target.suffix.lower() != ".outputsettings":
                reporter.note(f"{source.relative_to(workspace)}: OutputSettingsRef {ref} resolves to non-outputsettings file")
    if resolved:
        reporter.note(f"Resolved {resolved} OutputSettingsRef reference(s)")
    for item in sorted(unresolved):
        reporter.warn(f"Unresolved OutputSettingsRef: {item}")


def check_outputsettings(workspace: Path | None, moms_root: ET.Element, parameters: set[str], reporter: Reporter) -> None:
    if not workspace:
        return
    files = outputsettings_files(workspace)
    if not files:
        return
    reporter.note(f"Found {len(files)} output settings file(s)")
    has_oms_destination, has_oms_postprocessor = mtext_oms_status(workspace, reporter)
    if not has_oms_destination:
        reporter.warn("Output settings files found, but Configuration/mtext.conf.xml has no destination named OMS")
    elif not has_oms_postprocessor:
        reporter.warn("Destination OMS exists, but no OmsPostProcessor was detected")

    known_medium_tokens = moms_medium_tokens(moms_root)
    for path in files:
        root = parse_xml(path, reporter)
        if root is None:
            continue
        rel = path.relative_to(workspace)
        if local_name(root.tag) != "OutputSettings" or not root.tag.startswith(f"{{{MTEXT_DOM_NS}}}"):
            reporter.warn(f"{rel}: root must be OutputSettings in namespace {MTEXT_DOM_NS}")
            continue
        mediums = sorted({attr(target, "medium") for target in iter_elements(root, "Target") if attr(target, "medium")})
        if mediums:
            reporter.note(f"{rel}: target medium(s): {', '.join(mediums)}")
        unmatched = [medium for medium in mediums if normalize_token(medium) not in known_medium_tokens]
        if unmatched:
            reporter.note(
                f"{rel}: target medium(s) not visibly matched by stack names or Select values: "
                f"{', '.join(unmatched)}"
            )
        written_parameters = output_parameter_names(root)
        undeclared = sorted(
            name for name in written_parameters if name not in parameters and not is_system_parameter(name)
        )
        if undeclared:
            reporter.note(
                f"{rel}: output setting parameter(s) not declared under M/OMS Parameters: "
                f"{', '.join(undeclared)}"
            )
    check_outputsettings_refs(workspace, reporter)


def iter_json_components(node: object) -> Iterable[dict]:
    if isinstance(node, dict):
        if "type" in node or "key" in node:
            yield node
        for value in node.values():
            yield from iter_json_components(value)
    elif isinstance(node, list):
        for value in node:
            yield from iter_json_components(value)


def visible_dialog_roots(text: str) -> set[str]:
    roots: set[str] = set()
    for path in DIALOG_ROOT_RE.findall(text):
        parts = [part for part in path.split(".") if part]
        if not parts:
            continue
        roots.add(parts[0])
        roots.add(parts[-1])
    return roots


def check_formio(workspace: Path | None, reporter: Reporter) -> None:
    if not workspace:
        return
    graph = read_project_graph(workspace)
    source_files = list(workspace.rglob("*.template")) + list(workspace.rglob("*.model"))
    checked_structure: set[Path] = set()
    for source in source_files:
        text = collect_text(source)
        refs = CREATE_FORM_RE.findall(text)
        if not refs:
            continue
        project = project_for_file(workspace, source)
        if not project:
            continue
        roots = visible_dialog_roots(text)
        for ref in refs:
            target = resolve_formio(workspace, graph, project, ref)
            rel_source = source.relative_to(workspace)
            if not target:
                reporter.warn(f"{rel_source}: Form.io reference {ref} could not be resolved")
                continue
            check_structure = target not in checked_structure
            check_formio_json(workspace, source, target, roots, check_structure, reporter)
            checked_structure.add(target)


def check_formio_json(
    workspace: Path,
    source: Path,
    formio: Path,
    roots: set[str],
    check_structure: bool,
    reporter: Reporter,
) -> None:
    try:
        data = json.loads(formio.read_text(encoding="utf-8", errors="ignore"))
    except json.JSONDecodeError as exc:
        reporter.warn(f"{formio.relative_to(workspace)}: invalid Form.io JSON: {exc}")
        return
    if not isinstance(data, dict):
        reporter.warn(f"{formio.relative_to(workspace)}: Form.io root is not a JSON object")
        return
    if check_structure and "components" not in data:
        reporter.warn(f"{formio.relative_to(workspace)}: Form.io file should contain components")
    if check_structure and "display" not in data:
        reporter.note(f"{formio.relative_to(workspace)}: Form.io file has no display key")
    if not roots:
        return
    source_rel = source.relative_to(workspace)
    form_rel = formio.relative_to(workspace)
    unknown_roots: set[str] = set()
    for component in iter_json_components(data):
        key = component.get("key")
        if not isinstance(key, str) or "." not in key:
            continue
        root = key.split(".", 1)[0]
        if root and root not in roots and not root.startswith("_"):
            unknown_roots.add(root)
    if unknown_roots:
        reporter.note(
            f"{source_rel}: {form_rel} uses component root(s) not visible in nearby "
            f"dialogData.add(...) calls: {', '.join(sorted(unknown_roots))}"
        )


def validate(path: Path) -> int:
    reporter = Reporter()
    moms_file, workspace = resolve_input(path)
    if not moms_file:
        reporter.error(f"Could not locate Configuration/moms.conf.xml from {path}")
        return reporter.print()
    reporter.note(f"Checking {moms_file}")
    root = parse_xml(moms_file, reporter)
    if root is None:
        return reporter.print()
    if local_name(root.tag) != "Configuration" or not root.tag.startswith(f"{{{MOMS_NS}}}"):
        reporter.error("Root element must be Configuration in namespace http://www.kwsoft.de/moms/conf")
    stacks = check_unique(root, "Stack", "name", reporter)
    parameters, indexed = declared_parameters(root, reporter)
    check_unique(root, "StackGroupID", "groupId", reporter)
    check_unique(root, "PrinterQueue", "nameId", reporter)
    check_unique(root, "PrintType", "nameId", reporter)
    check_unique(root, "MailServer", "serverId", reporter)
    check_unique(root, "MailServerUser", "userId", reporter)
    reporter.note(f"Found {len(stacks)} stack(s), {len(parameters)} parameter(s), {len(indexed)} indexed parameter(s)")
    check_stack_groups(root, reporter)
    check_parameter_references(root, parameters, indexed, reporter)
    check_printing(root, reporter)
    check_mail(root, reporter)
    check_mtext_destinations(root, workspace, reporter)
    check_renderer_key_configuration(root, parameters, workspace, reporter)
    check_outputsettings(workspace, root, parameters, reporter)
    check_config_params(moms_file, workspace, reporter)
    check_configuration_resources(moms_file, workspace, reporter)
    check_formio(workspace, reporter)
    return reporter.print()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="Workspace root, Configuration directory, or moms.conf.xml")
    args = parser.parse_args(argv)
    return validate(Path(args.path).resolve())


if __name__ == "__main__":
    sys.exit(main())
