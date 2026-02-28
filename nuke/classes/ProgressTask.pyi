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

class ProgressTask(object):
    """
    ProgressTask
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
    def setProgress(self,i) -> Any:
        """
        self.setProgress(i) -> None.

        i is an integer representing the current progress
        """
        ...
    def setMessage(self,s) -> Any:
        """
        self.setMessage(s) -> None.

        set the message for the progress task
        """
        ...
    def isCancelled(self,) -> Any:
        """
        self.isCancelled() -> True if the user has requested the task to be cancelled.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
