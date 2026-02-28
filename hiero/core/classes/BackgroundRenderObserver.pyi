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

class BackgroundRenderObserver:
    """
    Observer of background renders.
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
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
    def onFrameRenderCancelled(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def onFrameRenderError(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def onFrameRenderInProgress(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def onFrameRenderQueued(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def onFrameRendered(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def onRenderQueued(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
