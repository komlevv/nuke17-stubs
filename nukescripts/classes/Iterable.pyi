"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import sys
import typing
from typing import *
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class Iterable(object):
    """

    """
    __slots__ = ()
    def __iter__(self) -> Any:
        """

        """
        ...
    def __subclasshook__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def GenericAlias(self,*args: Any, **kwargs: Any) -> Any:
        """
        Represent a PEP 585 generic type

        E.g. for t = list[int], t.__origin__ is list and t.__args__ is (int,).
        """
        ...
    __abstractmethods__ = frozenset({'__iter__'})
    _abc_impl: Any = None
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
