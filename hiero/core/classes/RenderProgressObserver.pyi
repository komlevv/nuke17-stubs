"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import typing
from typing import *
import hiero
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class RenderProgressObserver:
    """
    Observer for tracking the progress of renders on the frame server.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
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
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def __bool__(self, ) -> Any:
        """
        True if self else False
        """
        ...
    def isNull(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def updateProgress(self) -> Any:
        """
        RenderProgressObserver.updateProgress() -> called on progress of frame renders
        @param progressList: list of lists containing [filePath, frame, progress]
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
