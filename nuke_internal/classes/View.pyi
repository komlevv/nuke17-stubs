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

class View(object):
    """
    A named view.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __hash__(self, ) -> Any:
        """
        Return hash(self).
        """
        ...
    def __str__(self, ) -> Any:
        """
        Return str(self).
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def string(self,) -> str:
        """
        self.string() -> Name of view.
        @return: Name of view.
        """
        ...
    def value(self,) -> Any:
        """
        self.value() -> Value of view.
        @return: Value of view.
        """
        ...
