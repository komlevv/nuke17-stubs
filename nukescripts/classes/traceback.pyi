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

class traceback(object):
    """
    TracebackType(tb_next, tb_frame, tb_lasti, tb_lineno)
    --

    Create a new traceback object.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __getattribute__(self, name, ) -> Any:
        """
        Return getattr(self, name).
        """
        ...
    def __dir__(self,*args: Any, **kwargs: Any) -> Any:
        """
        Default dir() implementation.
        """
        ...
    tb_frame: Any = None
    tb_lasti: Any = None
    @property
    def tb_next(self) -> Any:
        """

        """
        ...
    @property
    def tb_lineno(self) -> Any:
        """

        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
