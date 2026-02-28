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

class SceneView_Knob(Unsigned_Knob):
    """
    Displays a list of items as a hierarchy.
    The hierarchy is specified using back or forward slashes within the item names
    to specify their level in the tree. Handles multiple selection of items within the tree.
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
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def getImportedItems(self,) -> Any:
        """
        self.getImportedItems() -> list

        Returns a list of strings containing all items imported into the knob.
        """
        ...
    def setImportedItems(self, items:list) -> None:
        """
        self.setImportedItems(items) -> None\n

        Sets a list of strings containing all items imported into the knob. This will overwrite the current imported items list.

        :param items: List of imported items.
        :return: None.
        """
        ...
    def getAllItems(self,) -> Any:
        """
        self.getAllItems() -> list

        Returns a list of strings containing all items that the knob can import.
        """
        ...
    def setAllItems(self, items:list, autoSelect:bool) -> None:
        """
        self.setAllItems(items, autoSelect) -> None

        Sets a list of strings containing all items that the knob can import.
        After calling this function, only items from this list can be imported into the nosde.

        :param items: List of imported items.
        :param autoSelect: If True, all items are automatically set as imported and selected.
        :return: None.
        """
        ...
    def addItems(self,) -> Any:
        """
        self.addItems() -> None

        Adds a list of string items to the knob. New items are automatically set as imported and selected.
        """
        ...
    def removeItems(self,) -> Any:
        """
        self.removeItems() -> None

        Removes a list of string items from the knob.
        """
        ...
    def getSelectedItems(self,) -> Any:
        """
        self.getSelectedItems() -> list

        Returns a list of strings containing all currently selected items in the knob.
        """
        ...
    def setSelectedItems(self,) -> Any:
        """
        self.setSelectedItems() -> None

        Takes a list of strings of items contained in the knob and sets them as selected.
        """
        ...
    def getHighlightedItem(self,) -> Any:
        """
        self.getHighlightedItem() -> string

        Returns a string containing the item which is currently highlighted.
        """
        ...
    Class: Any = None
    ClassID: Any = None
    animation: Any = None
    animations: Any = None
    array: Any = None
    arraySize: Any = None
    clearAnimated: Any = None
    clearFlag: Any = None
    copyAnimation: Any = None
    copyAnimations: Any = None
    critical: Any = None
    debug: Any = None
    defaultValue: Any = None
    deleteAnimation: Any = None
    dimensions: Any = None
    enabled: Any = None
    error: Any = None
    frame: Any = None
    fromScript: Any = None
    fullyQualifiedName: Any = None
    getAuthorMode: Any = None
    getAuthorModes: Any = None
    getDerivative: Any = None
    getFlag: Any = None
    getIntegral: Any = None
    getKeyIndex: Any = None
    getKeyList: Any = None
    getKeyTime: Any = None
    getNthDerivative: Any = None
    getNumKeys: Any = None
    getValue: Any = None
    getValueAt: Any = None
    hasExpression: Any = None
    height: Any = None
    isAnimated: Any = None
    isKey: Any = None
    isKeyAt: Any = None
    label: Any = None
    makeWidget: Any = None
    max: Any = None
    maximum: Any = None
    min: Any = None
    minimum: Any = None
    name: Any = None
    node: Any = None
    notDefault: Any = None
    removeKey: Any = None
    removeKeyAt: Any = None
    resetToDefault: Any = None
    resize: Any = None
    setAnimated: Any = None
    setAuthorMode: Any = None
    setDefaultValue: Any = None
    setEnabled: Any = None
    setExpression: Any = None
    setFlag: Any = None
    setKeyAt: Any = None
    setLabel: Any = None
    setName: Any = None
    setRange: Any = None
    setSingleValue: Any = None
    setTooltip: Any = None
    setValue: Any = None
    setValueAt: Any = None
    setVisible: Any = None
    singleValue: Any = None
    splitView: Any = None
    toScript: Any = None
    toScriptPrefix: Any = None
    tooltip: Any = None
    unsplitView: Any = None
    value: Any = None
    valueAt: Any = None
    vect: Any = None
    visible: Any = None
    warning: Any = None
    width: Any = None
