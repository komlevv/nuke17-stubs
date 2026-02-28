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

class FrameRange(object):
    """
    A frame range, with an upper and lower bound and an increment.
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
    def first(self,) -> Any:
        """
        self.first() -> int

        return the first frame of the range.
        """
        ...
    def last(self,) -> Any:
        """
        self.last() -> int

        return the last frame of the range.
        """
        ...
    def increment(self,) -> Any:
        """
        self.increment() -> int

        return the increment between two frames.
        """
        ...
    def setFirst(self,n) -> Any:
        """
        self.setFirst(n) -> None

        set the first frame of the range.
        """
        ...
    def setLast(self,n) -> Any:
        """
        self.setLast(n) -> None

        set the last frame of the range.
        """
        ...
    def setIncrement(self,n) -> Any:
        """
        self.setIncrement(n) -> None

        set the increment between two frames.
        """
        ...
    def frames(self,) -> Any:
        """
        self.frames() -> int

        return the numbers of frames defined in the range.
        """
        ...
    def getFrame(self,n) -> Any:
        """
        self.getFrame(n) -> int

        return the frame according to the index, parameter n must be between 0 and frames().
        """
        ...
    def isInRange(self,n) -> Any:
        """
        self.isInRange(n) -> int

        return if the frame is inside the range.
        """
        ...
    def minFrame(self,) -> Any:
        """
        self.minFrame() -> int

        return the minimum frame define in the range.
        """
        ...
    def maxFrame(self,) -> Any:
        """
        self.maxFrame() -> int

        return the maximum frame define in the range.
        """
        ...
    def stepFrame(self,) -> Any:
        """
        self.stepFrame() -> int

        return the absolute increment between two frames.
        """
        ...
