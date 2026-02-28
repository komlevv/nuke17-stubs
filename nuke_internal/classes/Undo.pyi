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

class Undo(object):
    """
    Undo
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
    def begin(self,*args: Any, **kwargs: Any) -> Any:
        """
        Begin a new user-visible group of undo actions.
        """
        ...
    def name(self,*args: Any, **kwargs: Any) -> Any:
        """
        Name current undo set.
        """
        ...
    def end(self,*args: Any, **kwargs: Any) -> Any:
        """
        Complete current undo set and add it to the undo list.
        """
        ...
    def new(self,*args: Any, **kwargs: Any) -> Any:
        """
        Same as end();begin().
        """
        ...
    def cancel(self,*args: Any, **kwargs: Any) -> Any:
        """
        Undoes any actions recorded in the current set and throws it away.
        """
        ...
    def undoSize(self,*args: Any, **kwargs: Any) -> Any:
        """
        Number of undo's that can be done.
        """
        ...
    def redoSize(self,*args: Any, **kwargs: Any) -> Any:
        """
        Number of redo's that can be done.
        """
        ...
    def undoTruncate(self,*args: Any, **kwargs: Any) -> Any:
        """
        Destroy any undo's greater or equal to n.
        """
        ...
    def redoTruncate(self,*args: Any, **kwargs: Any) -> Any:
        """
        Destroy any redo's greater or equal to n.
        """
        ...
    def undoDescribe(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return short description of undo n.
        """
        ...
    def redoDescribe(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return short description of redo n.
        """
        ...
    def undoDescribeFully(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return long description of undo n.
        """
        ...
    def redoDescribeFully(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return long description of redo n.
        """
        ...
    def undo(self,*args: Any, **kwargs: Any) -> Any:
        """
        Undoes 0'th undo.
        """
        ...
    def redo(self,*args: Any, **kwargs: Any) -> Any:
        """
        Redoes 0'th redo.
        """
        ...
    def disable(self,*args: Any, **kwargs: Any) -> Any:
        """
        Prevent recording undos until matching enable()
        """
        ...
    def enable(self,*args: Any, **kwargs: Any) -> Any:
        """
        Undoes the previous disable()
        """
        ...
    def disabled(self,*args: Any, **kwargs: Any) -> Any:
        """
        True if disable() has been called
        """
        ...
    def __enter__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def __exit__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
