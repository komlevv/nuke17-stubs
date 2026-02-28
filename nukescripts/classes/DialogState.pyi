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

class DialogState(object):
    """

    """
    def __init__(self) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def get(self, knob, defaultValue=None) -> Any:
        """
        Return the given knob's stored last state value.
        If none exists, defaultValue is returned.
        Values are stored in a dict referenced by knob name, so names must be unique!
        """
        ...
    def save(self, knob) -> Any:
        """
        Store the knob's current value as the 'last state' for the next time the dialog is opened.
        Values are stored in a dict referenced by knob name, so names must be unique!
        """
        ...
    def setKnob(self, knob, defaultValue=None) -> Any:
        """
        Convenience method for setting a value straight on a knob.
        """
        ...
    def saveValue(self, id, value) -> Any:
        """
        Stores the value with the given id.
        """
        ...
    def getValue(self, id, defaultValue=None) -> Any:
        """
        Recalls the value. If it was not set before, it will return the defaultValue.
        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables
        """
        ...
