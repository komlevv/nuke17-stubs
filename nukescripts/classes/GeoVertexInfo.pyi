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

class GeoVertexInfo(object):
    """
    Information on a single vertex in the selection
    """
    def __init__(self, objnum, index, value, position, normal) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def __lt__(self, other) -> Any:
        """
        The implementation of the Less Than operator serves the purpose of
        proper sorting of class instances, where the Object ID, followed by
        the Point Index are predominant over the actual position value of
        the selected point.
        This allows keeping the order of sorted points over changing location
        of the points.
        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables
        """
        ...
