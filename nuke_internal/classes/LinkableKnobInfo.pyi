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

class LinkableKnobInfo(object):
    """
    A linkable knob description. Holds a reference to a knob that may be linked to, as well as an indication whether this knob should be used as part of an absolute or relative expression and whether it is enabled.
    """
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
    def knob(self,) -> Any:
        """
        self.knob() -> Knob
        Returns the knob that may be linked to.
        """
        ...
    def absolute(self,) -> Any:
        """
        self.absolute() -> Boolean
        Returns whether the values of this knob should be treated as absolute or relative. This may be useful for positions.
        """
        ...
    def enabled(self,) -> Any:
        """
        self.enabled() -> Boolean
        Returns whether the knob is currently enabled or not.
        """
        ...
    def displayName(self,) -> Any:
        """
        self.displayName() -> String
        Returns the custom display name that will appear in Link-to menus.
        """
        ...
    def indices(self,) -> Any:
        """
        self.indices() -> List
        Returns a list of the knob channels that should be used with this linkable knob.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
