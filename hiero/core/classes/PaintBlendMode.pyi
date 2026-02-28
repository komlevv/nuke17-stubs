"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import typing
from typing import *
import hiero
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class PaintBlendMode(IntEnum):
    """
    Enum where members are also (and must be) ints
    """
    def _generate_next_value_(self,name, start, count, last_values) -> Any:
        """
        Generate the next value when not given.

        name: the name of the member
        start: the initial start value or None
        count: the number of existing members
        last_values: the list of values assigned
        """
        ...
    def _break_on_call_reduce(self, proto) -> Any:
        """

        """
        ...
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    _use_args_ = True
    _member_names_ = ['ColorBurn', 'ColorDodge', 'Difference', 'Exclusion', 'From', 'HardLight', 'Max', 'Min', 'Minus', 'Multiply', 'Over', 'Overlay', 'Plus', 'Screen', 'SoftLight', 'LinearBurn', 'LinearDodge']
    _member_map_ = {'ColorBurn': <PaintBlendMode.ColorBurn: 0>, 'ColorDodge': <PaintBlendMode.ColorDodge: 1>, 'Difference': <PaintBlendMode.Difference: 2>, 'Exclusion': <PaintBlendMode.Exclusion: 3>, 'From': <PaintBlendMode.From: 4>, 'HardLight': <PaintBlendMode.HardLight: 5>, 'Max': <PaintBlendMode.Max: 6>, 'Min': <PaintBlendMode.Min: 7>, 'Minus': <PaintBlendMode.Minus: 8>, 'Multiply': <PaintBlendMode.Multiply: 9>, 'Over': <PaintBlendMode.Over: 10>, 'Overlay': <PaintBlendMode.Overlay: 11>, 'Plus': <PaintBlendMode.Plus: 12>, 'Screen': <PaintBlendMode.Screen: 13>, 'SoftLight': <PaintBlendMode.SoftLight: 14>, 'LinearBurn': <PaintBlendMode.LinearBurn: 15>, 'LinearDodge': <PaintBlendMode.LinearDodge: 16>}
    _value2member_map_ = {0: <PaintBlendMode.ColorBurn: 0>, 1: <PaintBlendMode.ColorDodge: 1>, 2: <PaintBlendMode.Difference: 2>, 3: <PaintBlendMode.Exclusion: 3>, 4: <PaintBlendMode.From: 4>, 5: <PaintBlendMode.HardLight: 5>, 6: <PaintBlendMode.Max: 6>, 7: <PaintBlendMode.Min: 7>, 8: <PaintBlendMode.Minus: 8>, 9: <PaintBlendMode.Multiply: 9>, 10: <PaintBlendMode.Over: 10>, 11: <PaintBlendMode.Overlay: 11>, 12: <PaintBlendMode.Plus: 12>, 13: <PaintBlendMode.Screen: 13>, 14: <PaintBlendMode.SoftLight: 14>, 15: <PaintBlendMode.LinearBurn: 15>, 16: <PaintBlendMode.LinearDodge: 16>}
    _unhashable_values_ = []
    _member_type_: Any = None
    def __repr__(self, ) -> Any:
        """
        Return repr(self).
        """
        ...
    ColorBurn: Any = None
    ColorDodge: Any = None
    Difference: Any = None
    Exclusion: Any = None
    From: Any = None
    HardLight: Any = None
    Max: Any = None
    Min: Any = None
    Minus: Any = None
    Multiply: Any = None
    Over: Any = None
    Overlay: Any = None
    Plus: Any = None
    Screen: Any = None
    SoftLight: Any = None
    LinearBurn: Any = None
    LinearDodge: Any = None
    def __format__(self, format_spec, ) -> Any:
        """
        Default object formatter.
        """
        ...
    def __new__(self,cls, value) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    _missing_: Any = None
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    as_integer_ratio: Any = None
    bit_count: Any = None
    bit_length: Any = None
    conjugate: Any = None
    denominator: Any = None
    from_bytes: Any = None
    imag: Any = None
    numerator: Any = None
    real: Any = None
    to_bytes: Any = None
