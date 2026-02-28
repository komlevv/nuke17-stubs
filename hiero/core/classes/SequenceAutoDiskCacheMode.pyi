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

class SequenceAutoDiskCacheMode(IntEnum):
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
    _member_names_ = ['eUnknown', 'eManual', 'eAuto']
    _member_map_ = {'eUnknown': <SequenceAutoDiskCacheMode.eUnknown: -1>, 'eManual': <SequenceAutoDiskCacheMode.eManual: 0>, 'eAuto': <SequenceAutoDiskCacheMode.eAuto: 1>, 'eDefault': <SequenceAutoDiskCacheMode.eManual: 0>}
    _value2member_map_ = {-1: <SequenceAutoDiskCacheMode.eUnknown: -1>, 0: <SequenceAutoDiskCacheMode.eManual: 0>, 1: <SequenceAutoDiskCacheMode.eAuto: 1>}
    _unhashable_values_ = []
    _member_type_: Any = None
    def __repr__(self, ) -> Any:
        """
        Return repr(self).
        """
        ...
    eUnknown: Any = None
    eManual: Any = None
    eAuto: Any = None
    eDefault: Any = None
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
