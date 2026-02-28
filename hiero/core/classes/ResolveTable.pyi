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

class ResolveTable(object):
    """
    Used to store name/value pairs that can be resolved in strings.
    Example: Assuming the resolve table has an item "{filename}" that resolves to example.mov,
    Then calling resolveTable.resolve(taskObject, "someprefix_{filename}") will return "someprefix_example.mov"
    To use, create an object, call addResolver on it with whatever key/value pairs you want, and then you can call resolve on the object to resolve a string.
    You can also merge two ResolveTable objects, replacing existing key's with those in the ResolveTable passed in.
    And you can use functions to do the resolve. These take one parameter, the task that the resolve is applying to.
    For an example of how to use this, see FnExporterBase.py.
    """
    StringItem: Any = None
    CallbackItem: Any = None
    def __init__(self) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def duplicate(self) -> Any:
        """

        """
        ...
    def entries(self) -> Any:
        """

        """
        ...
    def entryCount(self) -> Any:
        """
        self.entryCount() -> returns the number of entries in this resolver.
        """
        ...
    def entryName(self, index) -> Any:
        """
        self.entryCount(index) -> returns the name of the entry based on the index.
        """
        ...
    def entryDescription(self, index) -> Any:
        """
        self.entryDescription(index) -> returns a description of the item, which can be used to populate a dialog to the user when they are picking keywords.
        """
        ...
    def addResolver(self, name, description, resolver) -> Any:
        """

        """
        ...
    def merge(self, resolver) -> Any:
        """

        """
        ...
    def pathSensitiveReplace(self, initialString, findValue, replaceValue, isPath) -> Any:
        """

        """
        ...
    def resolve(self, task, value, isPath=False) -> Any:
        """

        """
        ...
    def addEntriesToExportStructureViewer(self, viewer) -> Any:
        """

        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables
        """
        ...
