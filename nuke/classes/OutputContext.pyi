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

class OutputContext(object):
    """
    Describes a context in which expressions can be evaluated.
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
    def view(self,) -> Any:
        """
        view() -> int

        Return view number.
        """
        ...
    def setView(self,n) -> Any:
        """
        setView(n) -> True

        Set view number. The n argument is an integer in the range of 0 to number of views.
        """
        ...
    def frame(self,) -> Any:
        """
        frame() -> float

        Return frame value.
        """
        ...
    def setFrame(self,f) -> Any:
        """
        setFrame(f) -> True

        Set frame value. The f argument is a float.
        """
        ...
    def viewname(self,n) -> Any:
        """
        viewname(n) -> string

        Return name of the view. The n argument is an integer in the range of 0 to number of views.
        """
        ...
    def viewshort(self,n) -> Any:
        """
        viewshort(n) -> string

        Return short name of the view. The n argument is an integer in the range of 0 to number of views.
        """
        ...
    def viewcount(self,) -> Any:
        """
        viewcount() -> int

        Return number of views.
        """
        ...
    def viewFromName(self,name) -> Any:
        """
        viewFromName(name) -> int

        Returns the index of the view with name matching the argument name or -1 if there is no match.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
