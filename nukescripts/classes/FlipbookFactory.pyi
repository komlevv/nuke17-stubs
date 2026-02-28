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

class FlipbookFactory(object):
    """

    """
    def __init__(self) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def isRegistered(self, flipbook) -> bool:
        """
        Return whether a flipbook app with that name has already been registered.
        @param flipbook: FlipBookApplication object that's tested for.
        @return: bool
        """
        ...
    def register(self, flipbookApplication) -> None:
        """
        Register a flipbook app. It will fail if the flipbook app name isn't unique.
        @param flipbook: FlipBookApplication object to register
        @return: None
        """
        ...
    def getNames(self) -> list:
        """
        Returns a list of the names of all available flipbook apps.
        @return: list
        """
        ...
    def getApplication(self, name:str) -> Any:
        """
        Returns the flipbook app implementation with the given name, raises an exception if none could be found.
        @param name: The name of a flipbook that was registered.
        @return: FlipBookApplication
        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables
        """
        ...
