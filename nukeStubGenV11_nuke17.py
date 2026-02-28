# nukestubsgen_pep561_legacy_setuptools.py
# Run INSIDE Nuke (Script Editor: paste+run, or `nuke -t nukestubsgen_pep561_legacy_setuptools.py`)
#
# Changes vs previous:
# - python_requires is generated from the *actual embedded Python* (sys.version_info)
# - removed PEP 604 "X | Y" in injected signatures (uses Union[...] instead) to be safe on Python 3.9
#
# Output folder (versioned):
#   ~/.nuke/nuke-python-stubs/nuke17/pep561/
#
# Install:
#   cd ~/.nuke/nuke-python-stubs/nuke17/pep561
#   pip install -e .

from __future__ import annotations

import logging
import pathlib
import pprint
import random
import re
import inspect
import keyword
import sys
from textwrap import dedent, indent
from types import ModuleType
from typing import Any, Callable, Dict, Iterable, List, Match, NamedTuple, Optional, Sequence, Type, Union

import nuke

# ----------------------------
# Optional Hiero (Studio)
# ----------------------------
try:
    from hiero import ui, core  # type: ignore
    HIERO_AVAILABLE = True
except Exception:
    ui = None  # type: ignore
    core = None  # type: ignore
    HIERO_AVAILABLE = False

# ----------------------------
# Output / Logging (PEP 561 root)
# ----------------------------
def _nuke_major_version() -> int:
    """Best-effort Nuke major version for naming/versioned output."""
    major = getattr(nuke, "NUKE_VERSION_MAJOR", None)
    if isinstance(major, int) and major > 0:
        return major
    # Fallback to parsing NUKE_VERSION_STRING like "17.0v1".
    s = str(getattr(nuke, "NUKE_VERSION_STRING", ""))
    m = re.match(r"^(\d+)", s)
    if m:
        try:
            return int(m.group(1))
        except Exception:
            pass
    return 0


def _default_dist_name() -> str:
    major = _nuke_major_version()
    return f"nuke{major}-stubs" if major else "nuke-stubs"


NUKE_MAJOR = _nuke_major_version()

OUTPUT_ROOT = (
    pathlib.Path().home()
    / ".nuke"
    / "nuke-python-stubs"
    / (f"nuke{NUKE_MAJOR}" if NUKE_MAJOR else "nuke")
    / "pep561"
)
OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)

LOG_FILE = OUTPUT_ROOT / "nukestubsgen.log"
LOG_FILE.write_text("", encoding="utf-8")


def _setup_logger() -> logging.Logger:
    logger = logging.getLogger(__name__ + str(random.randint(0, 100000)))
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter("%(levelname)s - %(message)s"))

    fh = logging.FileHandler(LOG_FILE, encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter("%(levelname)s - %(message)s"))

    logger.addHandler(ch)
    logger.addHandler(fh)
    return logger


LOGGER = _setup_logger()


def _log_unknown_type(**kwargs: Any) -> None:
    LOGGER.debug("Unknown type: %s", pprint.pformat(kwargs, indent=4, width=120))


def _write_text(path: pathlib.Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _touch(path: pathlib.Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text("", encoding="utf-8")


def _ensure_py_typed(pkg_dir: pathlib.Path) -> None:
    _touch(pkg_dir / "py.typed")


def _ensure_pkg_chain(module_path: List[str]) -> None:
    """
    For module_path like ["hiero","core"], ensure intermediate packages exist:
      OUTPUT_ROOT/hiero/__init__.pyi + py.typed
    """
    cur = OUTPUT_ROOT
    for part in module_path[:-1]:
        cur = cur / part
        cur.mkdir(parents=True, exist_ok=True)
        _ensure_py_typed(cur)
        init_pyi = cur / "__init__.pyi"
        if not init_pyi.exists():
            _write_text(init_pyi, "from __future__ import annotations\n\n")


# ----------------------------
# Post-fixes / Inject / Global fixes
# ----------------------------
PostFixes = Dict[str, List[Dict[str, str]]]

NUKE_POST_FIXES: PostFixes = {
    "__init__": [
        # These signatures are aligned to Foundry's Nuke 17.0 Python API docs.
        {"old": r"def root\(.+", "new": "def root() -> Node:"},
        {"old": r"def recentFile\(.+", "new": "def recentFile(index: int) -> str:"},
        {
            "old": r"def createNode\(.+",
            # Docs: nuke.createNode(node, knobs, inpanel) -> Node
            "new": "def createNode(node: str, knobs: Optional[str] = None, inpanel: bool = True) -> Node:",
        },
        {"old": r"def tprint\(.+", "new": "def tprint(value, sep: str = ' ', end: str = '\n', file=sys.stdout) -> None:"},
        {
            "old": r"def executeBackgroundNuke\(.+",
            "new": (
                "def executeBackgroundNuke(exe_path: str, nodes: list, frameRange, views: list, "
                "limits: dict, continueOnError: bool = False, flipbookToRun: str = '', flipbookOptions: dict = {}) -> int:"
            ),
        },
        # Docs: nuke.allNodes(filter, group, recurseGroups) -> list
        {
            "old": r"def allNodes\(.+",
            "new": "def allNodes(filter: Optional[str] = None, group: Optional[Node] = None, recurseGroups: bool = False) -> list[Node]:",
        },
        {"old": r"def layers\(.+", "new": "def layers(node: Optional[Node] = None) -> list[str]:"},
        # Docs: nuke.selectedNodes(filter, recursive) -> list
        {
            "old": r"def selectedNodes\(.+",
            "new": "def selectedNodes(filter: Optional[str] = None, recursive: bool = False) -> list[Node]:",
        },
        # Docs: nuke.execute(nameOrNode, start, end, incr, views, continueOnError=False) -> None
        {
            "old": r"def execute\(.+",
            "new": (
                "def execute(nameOrNode: Union[Node, str], start: Optional[int] = None, end: Optional[int] = None, "
                "incr: Optional[int] = None, views: Optional[list[str]] = None, continueOnError: bool = False) -> None:"
            ),
        },
        {
            "old": r"def executeMultiple\(.+",
            "new": (
                "def executeMultiple(nodes: list[Node], ranges: Optional[int] = None, views: Optional[list[str]] = None, "
                "continueOnError: bool = False) -> None:"
            ),
        },
        {"old": r"def stripFrameRange\(.+", "new": "def stripFrameRange(clipname: str) -> str:"},
        {"old": r"def nodeTypes\(.+", "new": "def nodeTypes(force_plugin_load: bool = False) -> list[str]:"},
        # Docs: nuke.selectedNode() -> Node
        {"old": r"def selectedNode\(.+", "new": "def selectedNode() -> Node:"},
        # Docs: nuke.toNode(name) -> Node or None
        {"old": r"def toNode\(.+", "new": "def toNode(name: str) -> Optional[Node]:"},
        # Docs: nuke.thisNode() -> Node
        {"old": r"def thisNode\(.+", "new": "def thisNode() -> Node:"},
        # Docs: nuke.thisKnob() -> Knob
        {"old": r"def thisKnob\(.+", "new": "def thisKnob() -> Knob:"},
        # Docs: nuke.menu(name) -> MenuBar
        {"old": r"def menu\(.+", "new": "def menu(name: str) -> MenuBar:"},
        # Docs: nuke.toolbar(name) -> ToolBar
        {"old": r"def toolbar\(.+", "new": "def toolbar(name: str) -> ToolBar:"},
    ],
    "Menu": [
        {
            "old": r"def addCommand\(.+",
            "new": (
                "def addCommand(self, name: str, command: Optional[str] = None, shortcut: Optional[str] = None, "
                "icon: Optional[str] = None, tooltip: Optional[str] = None, index: Optional[Union[int, float]] = None, "
                "readonly: Optional[bool] = None, shortcutContext: Optional[int] = None, tag: Optional[int] = None, "
                "tagTarget: Optional[int] = None, nodeClass: str = '') -> Any:"
            ),
        }
    ],
    "MenuBar": [
        {
            "old": r"def addCommand\(.+",
            "new": (
                "def addCommand(self, name: str, command: Optional[str] = None, shortcut: Optional[str] = None, "
                "icon: Optional[str] = None, tooltip: Optional[str] = None, index: Optional[Union[int, float]] = None, "
                "readonly: Optional[bool] = None, shortcutContext: Optional[int] = None, tag: Optional[int] = None, "
                "tagTarget: Optional[int] = None, nodeClass: str = '') -> Any:"
            ),
        }
    ],

    "Knob": [
        # Docs: https://learn.foundry.com/nuke/developers/16.0/pythondevguide/_autosummary/nuke.Knob.html
        {"old": r"def setValue\(.+", "new": "def setValue(self, val: Any, chan: int = 0) -> bool:"},
        {"old": r"def setValueAt\(.+", "new": "def setValueAt(self, val: Any, time: int, chan: int = 0) -> bool:"},
        {"old": r"def value\(.+", "new": "def value(self, c: int = 0) -> Any:"},
        {"old": r"def node\(.+", "new": "def node(self) -> Node:"},
        {"old": r"def setExpression\(.+", "new": "def setExpression(self, expression: str, channel: int = -1, view: Optional[Union[str, int]] = None) -> bool:"},
    ],
    "Panel": [
        # Docs: https://learn.foundry.com/nuke/developers/13.1/pythondevguide/_autosummary/nuke.Panel.html
        {"old": r"def addSingleLineInput\(.+", "new": "def addSingleLineInput(self, name: str, value: str) -> bool:"},
        {"old": r"def addMultilineTextInput\(.+", "new": "def addMultilineTextInput(self, name: str, value: str) -> bool:"},
        {"old": r"def addBooleanCheckBox\(.+", "new": "def addBooleanCheckBox(self, name: str, value: bool) -> bool:"},
        {"old": r"def addEnumerationPulldown\(.+", "new": "def addEnumerationPulldown(self, name: str, value: str) -> bool:"},
        {"old": r"def show\(.+", "new": "def show(self) -> int:"},
        {"old": r"def value\(.+", "new": "def value(self, name: str) -> Optional[Any]:"},
        {"old": r"def setTitle\(.+", "new": "def setTitle(self, val: str) -> bool:"},
        {"old": r"def title\(.+", "new": "def title(self) -> str:"},
        {"old": r"def setWidth\(.+", "new": "def setWidth(self, val: int) -> bool:"},
        {"old": r"def width\(.+", "new": "def width(self) -> int:"},
    ],
    "ToolBar": [
        # ToolBar behaves like a menu container (addCommand/addMenu/etc.)
        {"old": r"def addCommand\(.+", "new": "def addCommand(self, name: str, command: Optional[Union[str, Callable[..., Any]]] = None, shortcut: Optional[str] = None, icon: Optional[str] = None, tooltip: Optional[str] = None, index: Optional[Union[int, float]] = None, readonly: Optional[bool] = None, shortcutContext: Optional[int] = None, tag: Optional[int] = None, tagTarget: Optional[int] = None, nodeClass: str = '') -> Any:"},
        {"old": r"def addMenu\(.+", "new": "def addMenu(self, **kwargs) -> Any:"},
        {"old": r"def addSeparator\(.+", "new": "def addSeparator(self, **kwargs) -> Any:"},
    ],
    "Node": [
        {"old": r"def knob\(.+", "new": "def knob(self, p: Union[str, int], follow_link: Optional[bool] = None) -> Knob:"},
        {"old": r"def input\(.+", "new": "def input(self, i: int) -> Optional[Node]:"},
        {"old": r"def setInput\(.+", "new": "def setInput(self, i: int, node: Optional[Node]) -> None:"},
        {"old": r"def setSelected\(.+", "new": "def setSelected(self, selected: bool) -> None:"},
        {"old": r"def name\(.+", "new": "def name(self) -> str:"},
        {"old": r"def setName\(.+", "new": "def setName(self, name: str, unique: bool = True) -> str:"},
        {"old": r"def Class\(.+", "new": "def Class(self) -> str:"},
        {"old": r"def xpos\(.+", "new": "def xpos(self) -> int:"},
        {"old": r"def ypos\(.+", "new": "def ypos(self) -> int:"},
        {"old": r"def setXpos\(.+", "new": "def setXpos(self, x: int) -> None:"},
        {"old": r"def setYpos\(.+", "new": "def setYpos(self, y: int) -> None:"},
        {"old": r"def dependencies\(.+", "new": "def dependencies(self, what: Any = None) -> list[Node]:"},
        {"old": r"def dependent\(.+", "new": "def dependent(self, what: Any = None, forceEvaluate: Optional[bool] = None) -> list[Node]:"},
        {"old": r"def rootNode\(.+", "new": "def rootNode(self) -> Node:"},
        {"old": r"def allKnobs\(.+", "new": "def allKnobs(self) -> list[Knob]:"},
        {"old": r"def knobs\(.+", "new": "def knobs(self) -> dict[str, Knob]:"},
    ],
}

# NOTE: changed to Union[...] (no PEP604 "X | Y")
NUKE_POST_INJECT: Dict[str, List[str]] = {
    "__init__": [
        "@overload\ndef execute(nameOrNode: Union[Node, str], frameRangeSet: FrameRange, views: Optional[list[View]] = None, continueOnError=False) -> None:",
        "@overload\ndef execute(nameOrNode: Union[Node, str], start: Optional[int] = None, end: Optional[int] = None, incr: Optional[int] = None, views: Optional[list[View]] = None, continueOnError=False) -> None:",
    ]
}

HIERO_CORE_POST_FIX: PostFixes = {
    "__init__": [
        {"old": r"def conformer\(.+", "new": "def conformer() -> Conformer:"},
        {"old": r"def project\(.+", "new": "def project(arg__1: str) -> Project:"},
        {"old": r"def projects\(.+", "new": "def projects(*args, **kwargs) -> Tuple[Project, ...]:"},
        {"old": r"def activeSequence\(.+", "new": "def activeSequence() -> hiero.core.Sequence:"},
    ],
}

HIERO_UI_POST_FIX: PostFixes = {
    "__init__": [
        {"old": r"def activeSequence\(.+", "new": "def activeSequence() -> hiero.core.Sequence:"},
        {
            "old": r"def getTimelineEditor\(.+",
            "new": "def getTimelineEditor(sequence: hiero.core.Sequence, creationFlag: Optional[hiero.ui.TimelineEditorCreationFlag] = None) -> hiero.ui.TimelineEditor:",
        },
    ],
}

GLOBAL_POST_FIXES = [
    {"old": r"\(Object\):", "new": ":"},
    {"old": r"(->|:)\s?((?:core|ui)\.[^,):]+)", "new": r"\1hiero.\2"},
]


def _apply_post_fixes(filename: str, header: str) -> str:
    mods = RuntimeSettings.post_fixes.get(filename, [])
    for m in mods:
        if re.search(m["old"], header):
            header = m["new"]
    return header


def global_post_fixes() -> None:
    for file in OUTPUT_ROOT.glob("**/*.pyi"):
        content = file.read_text(encoding="utf-8", errors="ignore")
        for fix in GLOBAL_POST_FIXES:
            content = re.sub(fix["old"], fix["new"], content)
        file.write_text(content, encoding="utf-8")


# ----------------------------
# Runtime Settings
# ----------------------------
class RuntimeSettings:
    guess: bool = True
    module: ModuleType
    path: pathlib.Path
    post_fixes: PostFixes
    class_imports_header: str

    def __new__(
            cls,
            module: ModuleType,
            path: pathlib.Path,
            class_imports_header: str,
            post_fixes: PostFixes,
    ):
        cls.module = module
        cls.path = path
        cls.post_fixes = post_fixes
        cls.class_imports_header = class_imports_header
        (path / "classes").mkdir(parents=True, exist_ok=True)
        _ensure_py_typed(path)


def get_classes_names() -> list[str]:
    files: List[str] = []
    for classes_dir in OUTPUT_ROOT.glob("**/classes"):
        for f in classes_dir.glob("[!__]*.pyi"):
            files.append(f.stem)
    return files


# ----------------------------
# Docs / Type guessing helpers
# ----------------------------
def get_docs(obj: object) -> str:
    docs = inspect.getdoc(obj) or ""
    return indent(f'"""\n{docs}\n"""', " " * 4)


def is_valid_object(obj: str) -> Optional[str]:
    try:
        callable(getattr(RuntimeSettings.module, obj))
        return obj
    except Exception:
        pass
    try:
        eval(obj)
        return obj
    except Exception:
        return None


class GuessType:
    types_match = {
        "optional": r"optional.+",
        "union": r"^(\w+) or (\w+)",
        "list": r"list|array",
        "tuple": r"tuple",
        "int": r"\b(int|integer|index|frame|i'th|\d)\b",
        "str": r"\b(str|string|class|prompt|clipboard|clipname|message|name|label|tooltip|text|file(\w+)?|path|code|script|shortcut|title)\b",
        "bool": r"bool|true|false",
        "dict": r"dict",
        "Iterable": r"sequence|(\(|\[)\w+, \w+(\)|\])",
        "int|float": r"min|max|coordinate|range|number|time|position|height|width|scale",
        "float": r"float",
        "Node": r"^(?:(a|the)\s)?node",
        "Knob": r"^(?:(a|the)\s)?knob",
        "Callable": r"callable",
        "None": r"\bNone\b",
    }

    def __init__(self, string: str):
        self.string = string.strip()

    def _re_search(self, pattern: str) -> Union[Match[str], None]:
        return re.search(pattern, self.string, re.I)

    def auto_guess(self, exclude: Optional[Iterable[str]] = None) -> Union[str, None]:
        for match_type, pattern in self.types_match.items():
            if exclude and match_type in exclude:
                continue
            m = self._re_search(pattern)
            if m:
                if match_type == "union":
                    return self.is_union(m)
                if match_type == "optional":
                    return self.is_optional()
                return match_type

        for cname in get_classes_names():
            if re.search(r"\b" + re.escape(cname) + r"\b", self.string):
                return cname
        return None

    def is_union(self, match: re.Match[str]) -> str:
        a = is_valid_object(match[1]) or self.auto_guess(exclude=["union"])
        b = is_valid_object(match[2]) or self.auto_guess(exclude=["union", a or ""])
        a = a or "Any"
        b = b or "Any"
        return f"Union[{a}, {b}]"

    def is_optional(self) -> str:
        inner = self.auto_guess(exclude=["optional"])
        if inner:
            return f"Optional[{inner}] = None"
        _log_unknown_type(_type="Optional", text=self.string)
        return "None"


class ArgsParser:
    args_regex = re.compile(r"(?<=\().+(?=\))")

    def __init__(self, fn_header: str, docs_arguments: Optional[Dict[str, str]] = None):
        self.fn_header = fn_header
        self.docs_arguments = docs_arguments

    def fix_args(self) -> None:
        patterns: Dict[str, Union[str, Callable[[Match[str]], str]]] = {
            r"(false|true)": lambda m: m.expand(r"\1").title(),
            r"(?<==)(\w+)(?=[^\.])\b": lambda m: is_valid_object(m.expand(r"\1")) or "None",
            r"\.\.\.,?": "",
            r"/,?": "",
            r"\[,(.+)\]": r",\1=None",
            r"(?<!\w)\[.+\]": "*args",
            r"=(?=\s+,|\s+\)|,)": "=None",
            r"\\(\w)": r"\\\\\1",
        }
        for pattern, sub in patterns.items():
            self.fn_header = re.sub(pattern, sub, self.fn_header)

    def guess_data_type(self) -> str:
        args = self._extract_args()
        guessed = self._guess_args(args)
        if guessed:
            return self.args_regex.sub(guessed, self.fn_header)
        return self.fn_header

    def _extract_args(self) -> List[str]:
        m = self.args_regex.search(self.fn_header)
        if not m:
            return []
        return [a.strip() for a in m.group().split(",") if a.strip()]

    @staticmethod
    def _annotation_syntax(_type: str) -> str:
        return f"={_type}" if _type == "None" else f":{_type}"

    def _guess_args(self, args: List[str]) -> Optional[str]:
        if not self.docs_arguments:
            return None
        docs_args = self.docs_arguments

        for i, arg in enumerate(list(args)):
            base = arg.split("=", 1)[0].strip()
            if base in docs_args:
                g = GuessType(docs_args[base]).auto_guess()
                if not g:
                    _log_unknown_type(_type="Arg", arg=base, doc=docs_args[base])
                    continue
                if "=" in arg:
                    left, right = arg.split("=", 1)
                    args[i] = f"{left}{self._annotation_syntax(g)}={right}"
                else:
                    args[i] = f"{arg}{self._annotation_syntax(g)}"
        return ", ".join(args)


class ReturnExtractor:
    def __init__(self, header_obj: "FunctionObject"):
        self.header_obj = header_obj

    @staticmethod
    def _guess_type(text: str) -> Optional[str]:
        return GuessType(text).auto_guess(exclude=["optional"])

    def extract(self) -> str:
        if not RuntimeSettings.guess:
            return "Any"

        if self.header_obj.return_argument:
            rv = self._guess_type(self.header_obj.return_argument)
            if rv:
                return rv

        try:
            sig = str(inspect.signature(self.header_obj.obj))
        except Exception:
            sig = None

        if sig:
            m = re.search(r"(?<=> ).+", sig)
            if m:
                ret = m.group().strip().rstrip(".")
                if is_valid_object(ret) and ret not in ("name",):
                    return ret
                g = self._guess_type(ret)
                if g:
                    return g

        docs = self.header_obj.docs
        m2 = re.search(r"(?<=[@:]return:)(.+)", docs)
        if m2:
            ret = m2.group().strip().rstrip(".")
            if is_valid_object(ret):
                return ret
            g = self._guess_type(ret)
            if g:
                return g

        return "Any"


# ----------------------------
# Function Header Extraction
# ----------------------------
class FunctionObject:
    def __init__(self, obj: object, fallback_name: str, is_class: bool = False):
        self._obj = obj
        self._fallback_name = fallback_name
        self._is_class = is_class

    @property
    def obj(self) -> object:
        if not hasattr(self._obj, "__name__"):
            try:
                self._obj.__dict__.setdefault("__name__", self._fallback_name)  # type: ignore[attr-defined]
            except Exception:
                pass
        return self._obj

    @property
    def is_class(self) -> bool:
        return self._is_class

    @property
    def docs(self) -> str:
        return inspect.getdoc(self._obj) or ""

    @property
    def docs_arguments(self) -> Optional[Dict[str, str]]:
        docs_args = re.findall(r"(?<=[@:]param[\s:])\s?(\w+)[\s:](.+)", self.docs)
        return dict(docs_args) or None

    @property
    def return_argument(self) -> Optional[str]:
        m = re.search(r"(?<=[@:]return:)(.+)", self.docs)
        return m.group().strip() if m else None

    @property
    def return_(self) -> str:
        return ReturnExtractor(self).extract()

    @property
    def header(self) -> str:
        fn_header = FnHeaderExtractor(self).extract()
        ap = ArgsParser(fn_header, self.docs_arguments)
        ap.fix_args()
        guessed = ap.guess_data_type()

        if guessed.endswith("):"):
            guessed = guessed[:-2] + f") -> {self.return_}:"
        return guessed


class FnHeaderExtractor:
    def __init__(self, header_obj: FunctionObject):
        self.header_obj = header_obj
        self.obj = header_obj.obj
        self.obj_name = getattr(self.obj, "__name__", "unknown")
        self.obj_docs = header_obj.docs
        self.is_class = header_obj.is_class

    def extract(self) -> str:
        header = self._header_constructor()
        if self.is_class:
            header = re.sub(r"(?<=\()(?!self)", "self,", header)
        return header

    def simple_header(self) -> str:
        return f"def {self.obj_name}(*args: Any, **kwargs: Any):"

    def _regex_extractor(self) -> str:
        extractor = re.compile(
            r"""
            ^(?:.+?\.)?
            (
              \b\w+\(
              (.+(?=\s->)|(.+)??\))
            )
            """,
            re.X,
        )
        m = extractor.search(self.obj_docs)
        if m:
            return f"def {m.group(1)}:"
        return self.simple_header()

    def _header_constructor(self) -> str:
        try:
            return f"def {self.obj_name}{inspect.signature(self.obj)}:"
        except ValueError:
            return self._regex_extractor()
        except TypeError:
            if inspect.isdatadescriptor(self.obj):
                return f"@property\ndef {self.obj_name}(self) -> Any:"
            return self.simple_header()
        except Exception:
            return self.simple_header()


def func_constructor(header_obj: FunctionObject, file_name: str) -> str:
    func_header = _apply_post_fixes(file_name, header_obj.header)
    dots = indent("...", " " * 4)
    return f"{func_header}\n{get_docs(header_obj.obj)}\n{dots}\n\n"


# ----------------------------
# Class Extraction -> classes/*.pyi
# ----------------------------
class ClassExtractor:
    def __init__(self, obj: Type[object]):
        self.obj = obj
        self.class_name: str = getattr(obj, "__name__", "Unknown")
        base = getattr(obj, "__base__", None)
        self.class_parent: str = getattr(base, "__name__", "object") if base else "object"

    def write(self) -> None:
        out = RuntimeSettings.path / "classes" / f"{self.class_name}.pyi"
        out.write_text(self._class_file() + "\n", encoding="utf-8")

    def _class_file(self) -> str:
        return dedent(
            """
            {imports}
            from . import *
            from typing import Any

            class {name}({parent}):
            {docs}
            {body}
            """
        ).format(
            imports=RuntimeSettings.class_imports_header,
            name=self.class_name,
            parent=self.class_parent,
            docs=get_docs(self.obj),
            body=self._get_class_body(),
        ).strip()

    def _get_class_body(self) -> str:
        dummy_class = type("dummy", (object,), {})
        class_dict: Dict[str, Any] = dict(getattr(self.obj, "__dict__", {}))
        class_dict.setdefault("__init__", dummy_class.__init__)
        class_dict.pop("__module__", None)
        class_dict.pop("__doc__", None)

        lines: List[str] = []

        def add_line(s: str) -> None:
            lines.append(s.rstrip())

        for member, obj in class_dict.items():
            if member in ("__weakref__",):
                continue

            if type(obj) in (float, int, str, list, tuple, set, dict, bool, frozenset):
                try:
                    add_line(f"{member} = {repr(obj)}")
                except Exception:
                    add_line(f"{member}: Any = None")
                continue

            if obj.__class__.__name__ == "Signal":
                add_line(f"{member} = Signal()")
                continue

            if (
                    inspect.ismethoddescriptor(obj)
                    or inspect.isfunction(obj)
                    or inspect.isbuiltin(obj)
                    or inspect.isgetsetdescriptor(obj)
            ):
                add_line(func_constructor(FunctionObject(obj=obj, fallback_name=member, is_class=True), self.class_name))
                continue

            add_line(f"{member}: Any = None")

        try:
            for name in sorted(set(dir(self.obj))):
                if name.startswith("_"):
                    continue
                if name in class_dict:
                    continue
                add_line(f"{name}: Any = None")
        except Exception:
            pass

        body = "\n".join(lines).strip() if lines else "..."
        return indent(body, " " * 4)


# ----------------------------
# Parse a module -> (functions, constants, class imports)
# ----------------------------
class StubsData(NamedTuple):
    builtin: str
    constants: str
    classes: str



def _is_valid_identifier(name: str) -> bool:
    return bool(name) and name.isidentifier() and not keyword.iskeyword(name)


def _write_fallback_class_stub(class_name: str, obj: Type[object]) -> bool:
    """Write a minimal class stub if full extraction fails, so imports stay valid."""
    try:
        base_obj = getattr(obj, "__base__", None)
        base_name = getattr(base_obj, "__name__", "object") if base_obj else "object"

        docs = inspect.getdoc(obj) or ""
        docs_block = indent(f'"""\n{docs}\n"""', " " * 4) if docs else indent('"""\n\n"""', " " * 4)

        content = (
            RuntimeSettings.class_imports_header.rstrip()
            + "\n\nfrom . import *\nfrom typing import Any\n\n"
            + f"class {class_name}({base_name}):\n"
            + docs_block
            + "\n"
            + indent("...", " " * 4)
            + "\n"
        )
        out = RuntimeSettings.path / "classes" / f"{class_name}.pyi"
        _write_text(out, content)
        return True
    except Exception as e:
        LOGGER.debug("Fallback class stub failed for %s: %s", class_name, e)
        return False


def _fallback_function_stub(name: str, obj: object) -> str:
    docs = inspect.getdoc(obj) or ""
    docs_block = indent(f'"""\n{docs}\n"""', " " * 4) if docs else indent('"""\n\n"""', " " * 4)
    return f"def {name}(*args: Any, **kwargs: Any) -> Any:\n{docs_block}\n{indent('...', ' ' * 4)}\n\n"

def parse_module() -> StubsData:
    builtin = ""
    constants = ""
    classes = ""

    modname = getattr(RuntimeSettings.module, "__name__", "<module>")

    class_ok = 0
    class_fail = 0
    fn_ok = 0
    fn_fail = 0

    for attr in dir(RuntimeSettings.module):
        if not _is_valid_identifier(attr):
            continue

        try:
            obj = getattr(RuntimeSettings.module, attr)
        except Exception:
            continue

        if inspect.isclass(obj):
            try:
                ClassExtractor(obj).write()
                classes += f"from .{attr} import {attr}\n"
                class_ok += 1
            except Exception as e:
                class_fail += 1
                LOGGER.debug("ClassExtractor failed for %s: %s", attr, e)
                # Ensure we don't leave a broken import behind
                if _write_fallback_class_stub(attr, obj):
                    classes += f"from .{attr} import {attr}\n"
            continue

        if inspect.isbuiltin(obj) or inspect.isfunction(obj) or inspect.ismethoddescriptor(obj):
            try:
                builtin += func_constructor(FunctionObject(obj, attr, False), "__init__")
                fn_ok += 1
            except Exception as e:
                fn_fail += 1
                LOGGER.debug("Function stub failed for %s: %s", attr, e)
                builtin += _fallback_function_stub(attr, obj)
            continue

        if attr.isupper():
            try:
                constants += f"{attr} = {repr(obj)}\n"
            except Exception:
                constants += f"{attr}: Any = ...\n"
            continue

        if attr == "env":
            try:
                constants += f"env = {repr({k: '' for k, _ in obj.items()})}\n"
            except Exception:
                constants += "env: Any = ...\n"
            continue

    if class_fail or fn_fail:
        LOGGER.info(
            "  %s parse summary: classes ok=%d failed=%d, functions ok=%d failed=%d",
            modname,
            class_ok,
            class_fail,
            fn_ok,
            fn_fail,
        )

    return StubsData(builtin=builtin, constants=constants, classes=classes)



# ----------------------------
# Generators
# ----------------------------
def generate_module_stubs(
        module_path: List[str],
        module_obj: ModuleType,
        post_fixes_map: PostFixes,
        imports_header: str,
        inject_overloads: Optional[List[str]] = None,
) -> None:
    _ensure_pkg_chain(module_path)

    rel_path = pathlib.Path(*module_path)
    out_pkg_path = OUTPUT_ROOT / rel_path

    RuntimeSettings(
        module=module_obj,
        path=out_pkg_path,
        class_imports_header=imports_header,
        post_fixes=post_fixes_map,
    )

    stubs = parse_module()

    init_file = dedent(
        """
        \"\"\"Stubs generated automatically from Nuke's internal interpreter.\"\"\"
        from __future__ import annotations

        import sys
        import typing
        from typing import *

        # Constants
        {constants}

        # Functions
        {builtin}
        """
    ).format(constants=stubs.constants, builtin=stubs.builtin).strip()

    if inject_overloads:
        init_file += "\n\n" + "\n\n".join(inject_overloads)

    pretty = ".".join(module_path)
    LOGGER.info("  Writing %s/__init__.pyi", pretty)
    _write_text(out_pkg_path / "__init__.pyi", init_file + "\n")

    LOGGER.info("  Writing %s/classes/__init__.pyi", pretty)
    _write_text(out_pkg_path / "classes" / "__init__.pyi", stubs.classes)

    _ensure_py_typed(out_pkg_path)


def generate_nuke_family_stubs() -> None:
    LOGGER.info("Generate Nuke-family stubs (.pyi only, PEP 561 layout)...")

    imports_header = dedent(
        """
        \"\"\"Stubs generated automatically from Nuke's internal interpreter.\"\"\"
        from __future__ import annotations
        import sys
        import typing
        from typing import *
        import nuke
        import PySide6
        from PySide6.QtWidgets import *
        from PySide6.QtCore import Signal
        """
    ).strip()

    module_names = ["nuke", "nuke_internal", "nukescripts", "ocionuke"]

    for name in module_names:
        try:
            mod = __import__(name)
        except Exception as e:
            LOGGER.info("  Skipping %s (cannot import): %s", name, e)
            continue

        fixes = NUKE_POST_FIXES if name in ("nuke", "nuke_internal") else {}
        inject = NUKE_POST_INJECT.get("__init__") if name == "nuke" else None

        generate_module_stubs(
            module_path=[name],
            module_obj=mod,
            post_fixes_map=fixes,
            imports_header=imports_header,
            inject_overloads=inject,
        )


def generate_hiero_stubs() -> None:
    if not HIERO_AVAILABLE:
        LOGGER.info("Hiero not available (not Nuke Studio). Skipping Hiero stubs.")
        return

    LOGGER.info("Generate Hiero stubs (.pyi only, PEP 561 layout)...")

    imports_header = dedent(
        """
        \"\"\"Stubs generated automatically from Nuke's internal interpreter.\"\"\"
        from __future__ import annotations
        import typing
        from typing import *
        import hiero
        import nuke
        import PySide6
        from PySide6.QtWidgets import *
        from PySide6.QtCore import Signal
        """
    ).strip()

    _ensure_pkg_chain(["hiero", "core"])

    if core is not None:
        generate_module_stubs(
            module_path=["hiero", "core"],
            module_obj=core,  # type: ignore[arg-type]
            post_fixes_map=HIERO_CORE_POST_FIX,
            imports_header=imports_header,
            inject_overloads=None,
        )

    if ui is not None:
        generate_module_stubs(
            module_path=["hiero", "ui"],
            module_obj=ui,  # type: ignore[arg-type]
            post_fixes_map=HIERO_UI_POST_FIX,
            imports_header=imports_header,
            inject_overloads=None,
        )


# ----------------------------
# Legacy setuptools packaging files
# ----------------------------
def _guess_dist_version() -> str:
    try:
        s = getattr(nuke, "NUKE_VERSION_STRING", None)
        if isinstance(s, str) and s.strip():
            s2 = re.sub(r"[vV]", ".", s.strip())
            s2 = re.sub(r"[^0-9.]+", "", s2)
            s2 = s2.strip(".")
            return s2 or "0.0.0"
    except Exception:
        pass

    try:
        maj = int(getattr(nuke, "NUKE_VERSION_MAJOR", 0))
        minr = int(getattr(nuke, "NUKE_VERSION_MINOR", 0))
        rel = int(getattr(nuke, "NUKE_VERSION_RELEASE", 0))
        if maj:
            return f"{maj}.{minr}.{rel}"
    except Exception:
        pass

    return "0.0.0"


def _python_requires_from_runtime() -> str:
    """
    Make python_requires match the embedded Python.
    Example: running on 3.9 -> ">=3.9,<3.10"
    """
    major = sys.version_info.major
    minor = sys.version_info.minor
    return f">={major}.{minor},<{major}.{minor + 1}"


def write_legacy_setuptools_files(dist_name: Optional[str] = None) -> None:
    if not dist_name:
        dist_name = _default_dist_name()
    version = _guess_dist_version()
    pyreq = _python_requires_from_runtime()

    readme = dedent(
        f"""
        # {dist_name}

        Stub-only package (PEP 561) generated from Nuke embedded Python.
        
        - Nuke version: {getattr(nuke, 'NUKE_VERSION_STRING', 'unknown')}

        ## Install (editable)
        ```bash
        pip install -e .
        ```

        ## Runtime
        - Generated with embedded Python: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}
        - python_requires: {pyreq}

        ## Notes
        - Contains `.pyi` and `py.typed` only.
        """
    ).strip() + "\n"

    setup_cfg = dedent(
        f"""
        [metadata]
        name = {dist_name}
        version = {version}
        description = PEP 561 stub-only package generated from Foundry Nuke embedded Python
        long_description = file: README.md
        long_description_content_type = text/markdown
        license = Proprietary
        classifiers =
            Typing :: Stubs Only
            Programming Language :: Python :: 3

        [options]
        zip_safe = False
        include_package_data = True
        python_requires = {pyreq}
        packages = find_namespace:

        [options.packages.find]
        where = .
        exclude =
            build*
            dist*
            *.egg-info*

        [options.package_data]
        * =
            *.pyi
            py.typed
        """
    ).strip() + "\n"

    setup_py = "from setuptools import setup\n\nif __name__ == '__main__':\n    setup()\n"

    manifest = dedent(
        """
        recursive-include . *.pyi
        recursive-include . py.typed
        include README.md
        include setup.cfg
        include setup.py
        include MANIFEST.in
        """
    ).strip() + "\n"

    _write_text(OUTPUT_ROOT / "README.md", readme)
    _write_text(OUTPUT_ROOT / "setup.cfg", setup_cfg)
    _write_text(OUTPUT_ROOT / "setup.py", setup_py)
    _write_text(OUTPUT_ROOT / "MANIFEST.in", manifest)


def nukestubsgen() -> None:
    LOGGER.info("Starting Stub Generation (PEP 561 + legacy setuptools packaging)...")

    # Versioned distribution name avoids pip conflicts between different Nuke versions.
    write_legacy_setuptools_files(dist_name=_default_dist_name())

    generate_nuke_family_stubs()
    generate_hiero_stubs()
    global_post_fixes()

    LOGGER.info('Done. Output (PEP 561 project root): "%s"', OUTPUT_ROOT)


if __name__ == "__main__":
    nukestubsgen()
else:
    nukestubsgen()
