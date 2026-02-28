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

class Channel_Knob(Knob):
    """
    A knob which lets you select a layer and enable or disable individual channels.
    self.__init__(s, label, depth) -> None
    Constructor.
    @param s: name.
    @param label: Optional name to appear in GUI. Defaults to the knob's name.
    @param depth: Optional number of channels with zero being the Nuke default number of channels. Defaults to 0.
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
    def layerSelector(self,) -> Any:
        """
        self.layerSelector() -> bool
        """
        ...
    def channelSelector(self,) -> Any:
        """
        self.channelSelector() -> bool
        """
        ...
    def checkMarks(self,) -> Any:
        """
        self.checkMarks() -> bool
        """
        ...
    def isChannelEnabled(self, name:str) -> bool:
        """
        self.isChannelEnabled(name) -> bool

        Test if a channel is enabled.
        @param name: The name of the channel.@return: True if the channel is enabled, False otherwise.
        """
        ...
    def enableChannel(self, name:str, b:bool) -> None:
        """
        self.enableChannel(name, b) -> None

        Enable or disable a channel.
        @param name: The name of the channel.
        @param b: True to enable the channel, False to disable it.
        @return: None
        """
        ...
    def setEnable(self, name:str) -> None:
        """
        self.setEnable(name) -> None

        Enable a channel.
        @param name: The name of the channel to enable.
        @return: None
        """
        ...
    def depth(self,) -> int:
        """
        self.depth() -> int

        Get the channel depth.
        @return: The depth of the channel as an int.
        """
        ...
    def inputKnob(self,) -> Any:
        """
        self.inputKnob() -> bool
        """
        ...
    def inputNumber(self,) -> Any:
        """
        self.inputNumber() -> int
        """
        ...
    def setInput(self, num:int|float) -> None:
        """
        self.setInput(num) -> None
        Set the input number for this knob.@param num: The number of the new input.
        @return: None
        """
        ...
    def value(self,) -> str:
        """
        self.value() -> str
        Get the name of the selected channel.
        @return: The name of the channel as a string.
        """
        ...
    def setValue(self, name:str) -> None:
        """
        self.setValue(name) -> None
        Set the selected channel using the channel name.
        @param name: The name of the new channel as a string.
        @return: None
        @raise ValueError exception if the channel doesn't exist.
        """
        ...
    Class: Any = None
    ClassID: Any = None
    clearAnimated: Any = None
    clearFlag: Any = None
    critical: Any = None
    debug: Any = None
    enabled: Any = None
    error: Any = None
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
    isAnimated: Any = None
    isKey: Any = None
    isKeyAt: Any = None
    label: Any = None
    makeWidget: Any = None
    name: Any = None
    node: Any = None
    notDefault: Any = None
    removeKey: Any = None
    removeKeyAt: Any = None
    resetToDefault: Any = None
    setAnimated: Any = None
    setAuthorMode: Any = None
    setEnabled: Any = None
    setExpression: Any = None
    setFlag: Any = None
    setLabel: Any = None
    setName: Any = None
    setTooltip: Any = None
    setValueAt: Any = None
    setVisible: Any = None
    toScript: Any = None
    toScriptPrefix: Any = None
    tooltip: Any = None
    visible: Any = None
    warning: Any = None
