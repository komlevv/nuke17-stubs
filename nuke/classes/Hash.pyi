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

class Hash(object):
    """
    A hash value for any number of objects.

    The append() method is used to add objects to the hash; the value will be recomputed efficiently as each new object is added.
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
    def __getattribute__(self, name, ) -> Any:
        """
        Return getattr(self, name).
        """
        ...
    def __setattr__(self, name, value, ) -> Any:
        """
        Implement setattr(self, name, value).
        """
        ...
    def __delattr__(self, name, ) -> Any:
        """
        Implement delattr(self, name).
        """
        ...
    def __lt__(self, value, ) -> Any:
        """
        Return self<value.
        """
        ...
    def __le__(self, value, ) -> Any:
        """
        Return self<=value.
        """
        ...
    def __eq__(self, value, ) -> Any:
        """
        Return self==value.
        """
        ...
    def __ne__(self, value, ) -> Any:
        """
        Return self!=value.
        """
        ...
    def __gt__(self, value, ) -> Any:
        """
        Return self>value.
        """
        ...
    def __ge__(self, value, ) -> Any:
        """
        Return self>=value.
        """
        ...
    def getHash(self,*args: Any, **kwargs: Any) -> Any:
        """
        Get the current value of the hash.
        """
        ...
    def setHash(self,*args: Any, **kwargs: Any) -> Any:
        """
        Set the current value of the hash.
        """
        ...
    def reset(self,*args: Any, **kwargs: Any) -> Any:
        """
        Reset the hash.
        """
        ...
    def append(self,*args: Any, **kwargs: Any) -> Any:
        """
        Add another value to the hash.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
