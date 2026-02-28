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

class FlipbookLUTPathRegistry(object):
    """
    A registery of all LUT files against LUTs for each specific flipbook.
    """
    def __init__(self) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def registerLUTPathForFlipbook(self, flipbook:str, lut:str, path:str) -> Any:
        """
        Register the given LUT file.
        @param flipbook: The unique name of the flipbook
        @param lut: The unique name for the LUT, e.g. 'sRGB' and 'rec709'
        @param path: Location of the flipbook specific file.
        """
        ...
    def getLUTPathForFlipbook(self, flipbook:str, lut:str) -> Any:
        """
        Return the path for the given flipbook and lut. May return an empty string if none registered.
        @param flipbook: The unique name of the flipbook
        @param lut: The unique name for the LUT, e.g. 'sRGB' and 'rec709'
        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables
        """
        ...
