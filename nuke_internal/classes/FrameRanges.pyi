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

class FrameRanges(object):
    """
    A sequence of FrameRange objects with convenience functions for iterating over all frames in all ranges.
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
    def __iter__(self, ) -> Any:
        """
        Implement iter(self).
        """
        ...
    def __next__(self, ) -> Any:
        """
        Implement next(self).
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def size(self,) -> Any:
        """
        size() -> int

        return the ranges number.
        """
        ...
    def add(self,r) -> Any:
        """
        add(r) -> None

        add a new frame range.
        """
        ...
    def minFrame(self,) -> Any:
        """
        minFrame() -> int

        get minimum frame of all ranges.
        """
        ...
    def maxFrame(self,) -> Any:
        """
        maxFrame() -> int

        get maximum frame of all ranges.
        """
        ...
    def clear(self,) -> Any:
        """
        clear() -> None

        reset all store frame ranges.
        """
        ...
    def compact(self,) -> Any:
        """
        compact() -> None

        compact all the frame ranges.
        """
        ...
    def toFrameList(self,) -> Any:
        """
        toFrameList() -> [int]

        return a list of frames in a vector
        """
        ...
    def getRange(self,) -> Any:
        """
        getRange()-> FrameRange

        return a range from the list
        """
        ...
